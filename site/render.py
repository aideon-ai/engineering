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
LINK_OR_CODE = re.compile(r"^(`{3,}|~{3,}).*?^\1[ \t]*$|``?[^`\n]+``?|(?<=\]\()([^()\s]+)", re.M | re.S)


def url(route):
    return f"{BASE}/{route}/" if route else f"{BASE}/"


def link(label, route):
    return f"[{label}]({url(route)})"


def write(route, title, body):
    destination = OUTPUT / f"{route or 'index'}.md"
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(f"---\ntitle: {json.dumps(title)}\n---\n\n{body.strip()}\n", encoding="utf-8")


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
    expected = {skill for group in MAP.values() for skill in group["skills"]}
    if rows.keys() != expected:
        raise ValueError(f"Skill guidance differs from map: {rows.keys() ^ expected}")
    index = ["Select an activity to see its inputs, outputs and installation command."]
    packages = [f"The marketplace currently lists version `{MARKETPLACE['metadata']['version']}`.",
                "## Complete installation",
                "```sh\nclaude plugin marketplace add aideon-ai/engineering\n"
                "claude plugin install engineering@aideon-engineering\n```"]
    if AVAILABLE == {"engineering"}:
        packages.append("The current release installs all skills in one plugin. The groups below organise the skill catalogue.")
    else:
        packages.append("Install an individual plugin after adding the marketplace, or install the complete bundle. "
                        f"Use the [command migration map]({REPO}/docs/command-migration.md) after upgrading from 0.5.0.")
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
            body = (
                f"{use}\n\n## When to skip\n\n{skip}\n\n"
                f"## Inputs\n\n{inputs}\n\n## Outputs\n\n{outputs}\n\n"
                f"## Run the skill\n\n"
                f"```sh\nclaude plugin install {provider}@aideon-engineering\n```\n\n"
                f"Run `/{provider}:{skill}` in Claude Code. "
                f"See [agent instructions]({agent_file}).\n\n"
                f"## Related activities\n\n{links}.\n\n## Provenance\n\n{provenance} "
                f"See the [source provenance record]({REPO}/plugins/engineering/UPSTREAM.md)."
            )
            write(f"skills/{skill}", title_of(skill), body)
    write("skills", "Skill catalogue", "\n\n".join(index))
    write("plugins", "Plugins and installation", "\n\n".join(packages))


def main():
    if OUTPUT.exists():
        shutil.rmtree(OUTPUT)
    docs = PLUGIN / "docs"
    routes = {
        SITE / "content/home.md": "",
        **{page: str(page.relative_to(SITE / "content").with_suffix(""))
           for page in (SITE / "content").rglob("*.md") if page.name != "home.md"},
        docs / "getting-started.md": "getting-started",
        docs / "choosing-a-workflow.md": "workflows",
        docs / "examples.md": "workflows/examples",
        **{docs / f"{name}.md": f"methodology/{name}" for name in
           ("architecture-and-requirements", "parallel-delivery", "quality-and-acceptance")},
        **{page: f"methodology/reference/{page.stem}" for page in (PLUGIN / "references").glob("*.md")},
        **{page: f"templates/{page.relative_to(PLUGIN / 'templates').with_suffix('')}"
           for page in (PLUGIN / "templates").rglob("*.md")},
    }
    for page, route in routes.items():
        title, body = read(page)
        body = rewrite(page, body, routes)
        if route == "getting-started" and AVAILABLE != {"engineering"}:
            body = body.replace("/engineering:setup-engineering", "/engineering-core:setup-engineering")
            body = body.replace("/engineering:engineering-guide", "/engineering-core:engineering-guide")
        if route == "workflows":
            body += "\n\n## Worked routes\n"
            for path in sorted((SITE / "content/workflows").glob("*.md")):
                text, _ = read(path)
                body += f"\n- {link(text, routes[path])}"
        write(route, title, body)
    template_links = [link(read(page)[0], route) for page, route in sorted(routes.items())
                      if route.startswith("templates/")]
    write("templates", "Templates and examples",
          "Use each template as an information contract. Include conditional fields when they apply.\n\n"
          + "\n".join(f"- {item}" for item in template_links))
    catalogue()


if __name__ == "__main__":
    main()
