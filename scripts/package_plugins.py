"""Generate the installable marketplace and command migration table."""

import argparse
import json
import os
import re
from pathlib import Path
from tempfile import TemporaryDirectory

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "plugins/engineering"
VERSION = "0.6.0"
OUTPUT = Path("dist/plugins")
MARKETPLACE = Path(".claude-plugin/marketplace.json")
LINK = re.compile(r"(?P<fence>^```[^\n]*\n.*?^```[ \t]*$)|\[(?P<label>[^\n\]]+)\]\((?P<url>[^\s()]+)\)", re.M | re.S)
STEPS = {"accept-a-change-request": "accept a change request", "integrate-a-parent": "integrate a parent",
         "work-through-the-map": "work through the map"}


def manifest(path):
    return json.loads(path.read_text())


def package_files(plugin, skills, owners):
    files = {}
    pending = {p.relative_to(SOURCE) for skill in skills for p in (SOURCE / "skills" / skill).rglob("*") if p.is_file()}
    pending.update(p.relative_to(SOURCE) for p in (SOURCE / "references").glob("*.md"))
    pending.add(Path("LICENSE-AI-HERO"))

    def destination(path):
        if path.parts[0] == "skills" and owners[path.parts[1]] != plugin:
            return Path("support", *path.parts[1:])
        return path

    while pending:
        source = pending.pop()
        dest = destination(source)
        if dest in files:
            continue
        text = (SOURCE / source).read_text()
        transition = False

        def resolve(match):
            nonlocal transition
            if match["fence"]:
                return match[0]
            url = match["url"]
            if "://" in url or url.startswith(("mailto:", "#")):
                return match[0]
            path, sep, anchor = url.partition("#")
            target = (SOURCE / source.parent / path).resolve()
            if not target.is_relative_to(SOURCE) or not target.is_file():
                raise ValueError(f"{source}: invalid package link {url}")
            target = target.relative_to(SOURCE)
            if target.parts[0] == "skills" and target.name == "SKILL.md" and owners[target.parts[1]] != plugin:
                transition = True
                skill = target.parts[1]
                command = f"`/{owners[skill]}:{skill}`"
                return f"{command} ({STEPS[anchor]})" if anchor else command
            pending.add(target)
            return f"[{match['label']}]({os.path.relpath(destination(target), dest.parent)}{sep}{anchor})"

        text = LINK.sub(resolve, text)
        if transition and source.name == "SKILL.md":
            header_end = text.index("\n---\n", 4) + 4
            guide = os.path.relpath("references/principles.md", dest.parent)
            text = (text[:header_end] + "\n\nWhen a destination skill belongs to another package, "
                    f"hand off the work if that skill is unavailable. See [workflow transitions]({guide}#workflow-transitions)." + text[header_end:])
        files[dest] = text
    files[Path("LICENSE")] = (ROOT / "LICENSE").read_text()
    return files


def generate():
    inventory = manifest(ROOT / "skills.json")
    owners = {skill: package for package, info in inventory.items() for skill in info["skills"]}
    mapped = sum(len(info["skills"]) for info in inventory.values())
    actual = {p.parent.name for p in SOURCE.glob("skills/*/SKILL.md")}
    if mapped != len(owners) or set(owners) != actual:
        raise ValueError("Each canonical skill must have exactly one owning plugin")
    result = {}

    def add_manifest(package, description, **extra):
        data = {"name": package, "version": VERSION, "author": {"name": "Aideon AI"},
                "description": description, **extra}
        result[OUTPUT / package / ".claude-plugin/plugin.json"] = json.dumps(data, indent=2) + "\n"
        return {"name": package, "source": f"./{OUTPUT}/{package}", "description": description}

    entries = [add_manifest("engineering", "Install the complete Engineering methodology.",
                            dependencies=[{"name": p, "version": VERSION} for p in inventory])]
    for package, info in inventory.items():
        entries.append(add_manifest(package, info["description"]))
        for path, content in package_files(package, info["skills"], owners).items():
            result[OUTPUT / package / path] = content
    result[OUTPUT / "engineering/LICENSE"] = (ROOT / "LICENSE").read_text()
    result[MARKETPLACE] = json.dumps({
        "name": "aideon-engineering", "owner": {"name": "Aideon AI"},
        "metadata": {"description": "Engineering skills for independent coding sessions and recursive delivery.",
                     "version": VERSION}, "plugins": entries,
    }, indent=2) + "\n"
    rows = "\n".join(f"| `/engineering:{skill}` | `/{owners[skill]}:{skill}` |" for skill in sorted(owners))
    result[Path("docs/command-migration.md")] = ("""# Engineering 0.6.0 command migration

Update the marketplace and the complete installation, then reload the plugins in the active session.

```bash
claude plugin marketplace update aideon-engineering
claude plugin update engineering@aideon-engineering
```

Run `/reload-plugins` in Claude Code. The bundle installs all seven specialist plugins.
Use the destination command from the table.

| 0.5.0 command | 0.6.0 command |
| --- | --- |
""" + rows + "\n")
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="check the tracked output")
    args = parser.parse_args()
    expected = generate()
    actual = {p.relative_to(ROOT) for p in (ROOT / OUTPUT).rglob("*") if p.is_file()}
    stale = actual - expected.keys()
    if args.check:
        changed = {p for p, data in expected.items() if not (ROOT / p).is_file() or (ROOT / p).read_text() != data}
        if changed or stale:
            parser.exit(1, "Regenerate packages with python3 scripts/package_plugins.py.\n"
                        + "\n".join(str(p) for p in sorted(changed | stale)) + "\n")
        return
    # Render before changing tracked output, so invalid source leaves existing packages intact.
    with TemporaryDirectory(dir=ROOT) as name:
        stage = Path(name)
        for path, content in expected.items():
            (stage / path).parent.mkdir(parents=True, exist_ok=True)
            (stage / path).write_text(content)
        for path in sorted(expected):
            (ROOT / path).parent.mkdir(parents=True, exist_ok=True)
            (stage / path).replace(ROOT / path)
        for path in sorted(stale):
            (ROOT / path).unlink()


if __name__ == "__main__":
    main()
