"""Generate the documentation routes from the checked-out marketplace and canonical files."""

import json
import re
import shutil
from pathlib import Path

SITE = Path(__file__).resolve().parent
ROOT = SITE.parent
PLUGIN = ROOT / "plugins/engineering"
OUTPUT = SITE / "src/content/docs"
BASE = "/engineering"
REPO = "https://github.com/aideon-ai/engineering/blob/main"
MAP = json.loads((ROOT / "skills.json").read_text())
MARKETPLACE = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text())
AVAILABLE = {entry["name"] for entry in MARKETPLACE["plugins"]}
CLAUDE_INSTALL = (
    "```sh\nclaude plugin marketplace add aideon-ai/engineering\n"
    "claude plugin install engineering@aideon-engineering\n```"
)
LINK_OR_CODE = re.compile(r"^(`{3,}|~{3,}).*?^\1[ \t]*$|``?[^`\n]+``?|(?<=\]\()([^()\s]+)", re.M | re.S)


def url(route):
    return f"{BASE}/{route}/" if route else f"{BASE}/"


def link(label, route):
    return f"[{label}]({url(route)})"


def write(route, title, body, **frontmatter):
    destination = OUTPUT / f"{route or 'index'}.md"
    destination.parent.mkdir(parents=True, exist_ok=True)
    entries = {"title": title, **frontmatter}
    metadata = "\n".join(f"{key}: {json.dumps(value)}" for key, value in entries.items())
    destination.write_text(f"---\n{metadata}\n---\n\n{body.strip()}\n", encoding="utf-8")


def read(source):
    title, body = source.read_text(encoding="utf-8").split("\n", 1)
    return title.removeprefix("# "), body


def rewrite(source, body, routes):
    def translate(match):
        href = match[2]
        if not href or href.startswith(("#", "//")) or ":" in href:
            return match[0]
        target, marker, fragment = href.partition("#")
        if target.startswith("/"):
            return BASE + href
        path = (source.parent / target).resolve()
        if path == PLUGIN / "README.md" and fragment == "install":
            return url("getting-started") + "#claude-code"
        if path in routes:
            return url(routes[path]) + marker + fragment
        if not path.is_relative_to(ROOT) or not path.exists():
            raise ValueError(f"{source.relative_to(ROOT)} has missing link {href}")
        return f"{REPO}/{path.relative_to(ROOT).as_posix()}{marker}{fragment}"

    return LINK_OR_CODE.sub(translate, body)


def title_of(skill):
    return {"tdd": "Test-driven development"}.get(skill, skill.replace("-", " ").capitalize())


def catalogue():
    rows = {}
    for line in (SITE / "skill-guidance.tsv").read_text(encoding="utf-8").splitlines():
        name, use, skip, inputs, outputs, related, upstream = line.split("\t")
        if name in rows:
            raise ValueError(f"Duplicate skill guidance for {name}")
        rows[name] = (use, skip, inputs, outputs, related.split(","), upstream)
    expected = {skill for group in MAP.values() for skill in group["skills"]}
    if rows.keys() != expected:
        raise ValueError(f"Skill guidance differs from map: {rows.keys() ^ expected}")
    index = ["Select an activity to see its inputs, outputs and installation command."]
    packages = [
        f"The marketplace currently lists version `{MARKETPLACE['metadata']['version']}`.",
        "## Complete installation",
        f"[Install the complete collection]({url('getting-started')}#claude-code) "
        "or use the commands below to install selected plugins.",
    ]
    bundled = AVAILABLE != {"engineering"}
    if bundled:
        packages.append(f"After upgrading from 0.5.0, see the [command migration map]({REPO}/docs/command-migration.md).")
    else:
        packages.append("The current release installs all skills in one plugin. The groups below organise the skill catalogue.")
    for package, group in MAP.items():
        provider = package if package in AVAILABLE else "engineering"
        pairs = [(skill, link(title_of(skill), f"skills/{skill}")) for skill in group["skills"]]
        index.extend([f"## {group['title']}", "\n".join(f"- {item}" for _, item in pairs)])
        packages.extend([f"## {group['title']}", group["description"],
                         ", ".join(item for _, item in pairs) + "."])
        if package in AVAILABLE:
            packages.append(f"```sh\nclaude plugin install {package}@aideon-engineering\n```")
        for skill, _ in pairs:
            use, skip, inputs, outputs, related, upstream = rows[skill]
            links = ", ".join(link(title_of(item), f"skills/{item}") for item in related)
            sources = " and ".join(f"`{source}`" for source in upstream.split(" and "))
            provenance = "Original Engineering skill." if upstream == "—" else f"Adapted from {sources} in AI Hero."
            agent_file = f"{REPO}/plugins/engineering/skills/{skill}/SKILL.md"
            source_links = f"[Canonical agent instructions]({agent_file})"
            if bundled:
                installed = f"{REPO}/dist/plugins/{provider}/skills/{skill}/SKILL.md"
                source_links = f"[Packaged agent instructions]({installed}) · {source_links}"
            body = (
                f"{use}\n\n## When to skip\n\n{skip}\n\n"
                f"## Inputs\n\n{inputs}\n\n## Outputs\n\n{outputs}\n\n"
                f"## Run the skill\n\n"
                f"[Add the marketplace]({url('getting-started')}#claude-code) before installing the plugin.\n\n"
                f"```sh\nclaude plugin install {provider}@aideon-engineering\n```\n\n"
                f"Run `/{provider}:{skill}` in Claude Code.\n\n"
                f"{source_links}\n\n"
                f"## Related activities\n\n{links}.\n\n## Provenance\n\n{provenance} "
                f"See the [source provenance record]({REPO}/plugins/engineering/UPSTREAM.md)."
            )
            write(f"skills/{skill}", title_of(skill), body)
    write("skills", "Skill catalogue", "\n\n".join(index))
    write("plugins", "Plugins", "\n\n".join(packages))


def adoption_commands(body):
    bundled = AVAILABLE != {"engineering"}
    skill = ("dist/plugins/engineering-assurance" if bundled else "plugins/engineering") + "/skills/verify"
    linked = (
        "```sh\ngit clone https://github.com/aideon-ai/engineering.git\n```\n\n"
        "```sh\nmkdir -p .agents/skills\n"
        f'ln -s "$(cd ../engineering && pwd)/{skill}" .agents/skills/verify\n```'
    )
    evidence = (
        "In a local trial, Codex 0.173.0 and OpenCode 1.19.6 discovered the linked packaged "
        "skill and opened all six supporting files. The trial covered discovery and file access. "
        "The skills.sh 1.10.1 installer omitted those files when copying the skill."
        if bundled else
        "These commands use the complete Engineering package. The recorded cross-harness "
        "discovery trial used the later specialist layout."
    )
    return (body.replace("<!-- claude-install -->", CLAUDE_INSTALL)
            .replace("<!-- linked-install -->", linked)
            .replace("<!-- compatibility -->", evidence))


def main():
    if OUTPUT.exists():
        shutil.rmtree(OUTPUT)
    docs = PLUGIN / "docs"
    routes = {
        SITE / "content/home.md": "",
        **{page: str(page.relative_to(SITE / "content").with_suffix(""))
           for page in (SITE / "content").rglob("*.md") if page.name != "home.md"},
        docs / "examples.md": "workflows/examples",
        **{docs / f"{name}.md": f"methodology/{name}" for name in
           ("architecture-and-requirements", "parallel-delivery", "quality-and-acceptance")},
        **{page: f"methodology/reference/{page.stem}" for page in (PLUGIN / "references").glob("*.md")},
        **{page: f"templates/{page.relative_to(PLUGIN / 'templates').with_suffix('')}"
           for page in (PLUGIN / "templates").rglob("*.md")},
    }
    for page, route in routes.items():
        title, body = read(page)
        body = rewrite(page, body, {
            **routes,
            docs / "getting-started.md": "getting-started",
            docs / "choosing-a-workflow.md": "workflows",
        })
        if route == "getting-started":
            body = adoption_commands(body)
        if route == "":
            tagline, body = body.strip().split("\n\n", 1)
            write(route, title, body, template="splash", hero={
                "tagline": tagline,
                "actions": [
                    {"text": "Get started", "link": url("getting-started"), "variant": "primary"},
                    {"text": "Explore the approach", "link": url("") + "#from-uncertainty-to-accepted-software", "variant": "secondary"},
                ],
            })
        else:
            write(route, title, body)
    template_links = [link(read(page)[0], route) for page, route in sorted(routes.items())
                      if route.startswith("templates/")]
    write("templates", "Templates and examples",
          "Use each template as an information contract. Include conditional fields when they apply.\n\n"
          + "\n".join(f"- {item}" for item in template_links))
    catalogue()
    notices = []
    for package, name in (("geist", "Geist"), ("geist-mono", "Geist Mono"), ("newsreader", "Newsreader")):
        notice = (SITE / f"node_modules/@fontsource-variable/{package}/LICENSE").read_text(encoding="utf-8")
        notices.append(f"## {name}\n\n```text\n{notice.strip()}\n```")
    write("about/typeface-licences", "Typeface licences", "\n\n".join(notices))


if __name__ == "__main__":
    main()
