"""Generate the documentation routes from the checked-out plugins and repository documentation."""

import json
import re
import shutil
from pathlib import Path

SITE = Path(__file__).resolve().parent
ROOT = SITE.parent
PLUGINS = ROOT / "plugins"
DOCS = ROOT / "docs"
OUTPUT = SITE / "src/content/docs"
BASE = "/engineering"
REPO = "https://github.com/aideon-ai/engineering/blob/main"
MARKETPLACE = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text())
VERSION = MARKETPLACE["metadata"]["version"]
BUNDLE = "engineering"
# Each shared authoring template is published from one producing skill's copy.
TEMPLATES = {
    "work/work-item": "engineering-planning/skills/plan-tasks/assets/work-item.md",
    "requirements/proposed-specification": "engineering-design/skills/specify/assets/proposed-specification.md",
    "requirements/current-requirements": "engineering-planning/skills/define-stories/assets/current-requirements.md",
    "architecture/domain-and-interface": "engineering-design/skills/design-domains/assets/domain-and-interface.md",
    "architecture/glossary-and-adr": "engineering-design/skills/design-domains/assets/glossary-and-adr.md",
    "delivery/change-request": "engineering-delivery/skills/implement/assets/change-request.md",
    "delivery/review-and-verification": "engineering-assurance/skills/verify/assets/review-and-verification.md",
    "delivery/handoff-and-integration": "engineering-improvement/skills/handoff/assets/handoff-and-integration.md",
}
CLAUDE_INSTALL = (
    "```sh\nclaude plugin marketplace add aideon-ai/engineering\n"
    "claude plugin install engineering@aideon-engineering\n```"
)


def plugin_map():
    """Read the specialist plugins, in marketplace order, from their own directories."""
    groups = {}
    for entry in MARKETPLACE["plugins"]:
        name = entry["name"]
        if name == BUNDLE:
            continue
        manifest = json.loads((ROOT / entry["source"] / "plugin.json").read_text())
        skills = sorted(path.parent.name for path in (ROOT / entry["source"]).glob("skills/*/SKILL.md"))
        groups[name] = {"title": name.removeprefix("engineering-").capitalize(),
                        "description": manifest["description"], "skills": skills}
    return groups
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
    groups = plugin_map()
    expected = {skill for group in groups.values() for skill in group["skills"]}
    if rows.keys() != expected:
        raise ValueError(f"Skill guidance differs from the plugin directories: {rows.keys() ^ expected}")
    order = list(rows)
    index = ["Select an activity to see its inputs, outputs and installation commands."]
    packages = [
        f"The marketplace lists version `{VERSION}`. Each plugin is a directory in the repository.",
        "## Complete installation",
        f"[Install the complete collection]({url('getting-started')}#claude-code) in Claude Code, "
        "or install the plugins you need. Codex and other agents install the specialist plugins or "
        "individual skills.",
    ]
    for package, group in groups.items():
        skills = sorted(group["skills"], key=order.index)
        pairs = [(skill, link(title_of(skill), f"skills/{skill}")) for skill in skills]
        index.extend([f"## {group['title']}", "\n".join(f"- {item}" for _, item in pairs)])
        packages.extend([f"## {group['title']}", group["description"],
                         ", ".join(item for _, item in pairs) + ".",
                         f"```sh\nclaude plugin install {package}@aideon-engineering\n"
                         f"codex plugin add {package}@aideon-engineering\n```",
                         f"[Plugin directory]({REPO.replace('/blob/', '/tree/')}/plugins/{package})"])
        for skill, _ in pairs:
            use, skip, inputs, outputs, related, upstream = rows[skill]
            links = ", ".join(link(title_of(item), f"skills/{item}") for item in related)
            sources = " and ".join(f"`{source}`" for source in upstream.split(" and "))
            provenance = "Original Engineering skill." if upstream == "—" else f"Adapted from {sources} in AI Hero."
            source = f"{REPO.replace('/blob/', '/tree/')}/plugins/{package}/skills/{skill}"
            body = (
                f"{use}\n\n## When to skip\n\n{skip}\n\n"
                f"## Inputs\n\n{inputs}\n\n## Outputs\n\n{outputs}\n\n"
                f"## Run the skill\n\n"
                f"The `{skill}` skill belongs to the `{package}` plugin. "
                f"[Add the marketplace]({url('getting-started')}#2-install-from-github) for your agent first.\n\n"
                f"| Agent | Install | Run |\n| --- | --- | --- |\n"
                f"| Claude Code | `claude plugin install {package}@aideon-engineering` | `/{package}:{skill}` |\n"
                f"| Codex | `codex plugin add {package}@aideon-engineering` | `${package}:{skill}` |\n"
                f"| Other agents | `npx skills add aideon-ai/engineering --skill {skill}` | Ask the agent to use `{skill}` |\n\n"
                f"[Skill directory]({source})\n\n"
                f"## Related activities\n\n{links}.\n\n## Provenance\n\n{provenance} "
                f"See the [source provenance record]({REPO}/UPSTREAM.md)."
            )
            write(f"skills/{skill}", title_of(skill), body)
    write("skills", "Skill catalogue", "\n\n".join(index))
    write("plugins", "Plugins", "\n\n".join(packages))


def adoption_commands(body):
    codex = (
        "```sh\ncodex plugin marketplace add aideon-ai/engineering\n"
        "codex plugin add engineering-assurance@aideon-engineering\n```"
    )
    skills = (
        "```sh\nnpx skills add aideon-ai/engineering --skill verify --agent opencode\n```"
    )
    return (body.replace("<!-- claude-install -->", CLAUDE_INSTALL)
            .replace("<!-- codex-install -->", codex)
            .replace("<!-- skills-install -->", skills)
            .replace("<!-- version -->", VERSION))


def main():
    if OUTPUT.exists():
        shutil.rmtree(OUTPUT)
    docs = DOCS / "guides"
    routes = {
        SITE / "content/home.md": "",
        **{page: str(page.relative_to(SITE / "content").with_suffix(""))
           for page in (SITE / "content").rglob("*.md") if page.name != "home.md"},
        docs / "examples.md": "workflows/examples",
        **{docs / f"{name}.md": f"methodology/{name}" for name in
           ("architecture-and-requirements", "parallel-delivery", "quality-and-acceptance")},
        **{page: f"methodology/reference/{page.stem}" for page in (DOCS / "methodology").glob("*.md")},
        **{page: f"templates/examples/{page.stem}" for page in (DOCS / "examples").glob("*.md")},
        **{PLUGINS / path: f"templates/{route}" for route, path in TEMPLATES.items()},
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
