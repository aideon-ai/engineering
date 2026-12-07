"""Check the repository marketplace and exercise the recursive Git lifecycle."""

import json
import os
import queue
import re
import shutil
import subprocess
import sys
import tempfile
import threading
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PLUGINS = ROOT / "plugins"
BUNDLE = "engineering"
SPECIALISTS = (
    "engineering-core", "engineering-discovery", "engineering-design", "engineering-planning",
    "engineering-delivery", "engineering-assurance", "engineering-improvement",
)
SKILLS = {
    "intake", "specify", "plan-epics", "plan-features", "define-stories",
    "plan-tasks", "design-domains", "implement", "code-review", "verify", "integrate",
    "engineering-guide", "setup-engineering", "triage", "grilling", "grill-me",
    "grill-with-docs", "wayfinder", "research", "prototype", "diagnosing-bugs",
    "improve-codebase-architecture", "manage-workstream", "tdd", "handoff",
    "writing-for-agents", "retro", "to-questionnaire",
}
METHODOLOGY = {
    "principles", "work-model", "domain-model", "documentation-model",
    "git-lifecycle", "verification",
}
# Authoring templates travel with the skills that create the record.
TEMPLATE_PRODUCERS = {
    "proposed-specification.md": ("specify", "grill-with-docs", "improve-codebase-architecture"),
    "current-requirements.md": ("define-stories",),
    "domain-and-interface.md": ("design-domains",),
    "glossary-and-adr.md": ("design-domains",),
    "work-item.md": ("plan-epics", "plan-features", "define-stories", "plan-tasks", "triage", "diagnosing-bugs"),
    "change-request.md": ("implement",),
    "review-and-verification.md": ("code-review", "verify"),
    "handoff-and-integration.md": ("handoff", "manage-workstream", "integrate"),
}
# Shared references normally reuse the whole file and must stay identical.
# These copies are adapted to each skill's role and may differ.
ADAPTED_REFERENCES = {
    "DEEPENING.md": "links to each skill's own domain-boundary reference",
    "developer-testing.md": "implement applies the rules as author, tdd within the test-first loop",
    "git-lifecycle.md": "setup configures, implement authors, manage-workstream coordinates",
    "requirements-reasoning.md": "specify chooses test seams, define-stories keeps requirement identity",
}
SETUP_SEEDS = (
    "agent-entry-point", "issue-tracker-github", "issue-tracker-gitlab",
    "issue-tracker-local", "issue-tracker-other", "triage-labels", "work-labels",
    "issue-templates",
    "git-workflow", "domain", "verification",
)
FENCED_EXAMPLE = re.compile(r"^```[^\n]*\n.*?^```[ \t]*$", re.M | re.S)
LINK = re.compile(r"]\(([^\s()]+)\)")
AGENT_PLUGINS_SCHEMA = "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json"
AGENT_PLUGINS_FIELDS = {"$schema", "name", "version", "description", "author", "homepage",
                        "repository", "license", "keywords", "extensions"}
SKILLS_CLI = "skills@1.10.1"
OPENCODE = "opencode-ai@1.19.6"
SLASH_COMMAND = re.compile(r"`/engineering[a-z-]*:[a-z-]+`")


def run(cwd, *args, env=None, expected_status=0, timeout=30):
    result = subprocess.run(
        args, cwd=cwd, env=env, text=True, capture_output=True, timeout=timeout, check=False
    )
    if result.returncode != expected_status:
        raise AssertionError(
            f"{args} returned {result.returncode}, expected {expected_status}\n"
            f"{result.stdout}{result.stderr}"
        )
    return result.stdout.strip()


def manifest(path):
    return json.loads(path.read_text())


def skill_dirs():
    return {path.parent.name: path.parent for path in PLUGINS.glob("*/skills/*/SKILL.md")}


def copy_marketplace(destination, commit=False):
    """Copy the installable files: both marketplace manifests and the plugin directories."""
    destination.mkdir(parents=True)
    for path in (".claude-plugin", ".agents", "plugins"):
        shutil.copytree(ROOT / path, destination / path)
    if commit:
        run(destination, "git", "init", "-q")
        run(destination, "git", "add", "-A")
        run(destination, "git", "-c", "user.name=fixture", "-c", "user.email=fixture@example.invalid",
            "-c", "commit.gpgsign=false", "commit", "-qm", "Marketplace fixture")
    return destination


def isolated_home(base):
    """Environment for tools that read configuration from the home and XDG directories."""
    home = base / "home"
    home.mkdir(exist_ok=True)
    return {**os.environ, "HOME": str(home), "XDG_CONFIG_HOME": str(home / ".config"),
            "XDG_DATA_HOME": str(home / ".local/share"), "XDG_CACHE_HOME": str(home / ".cache"),
            "XDG_STATE_HOME": str(home / ".local/state"), "npm_config_cache": str(base / "npm"),
            "DISABLE_TELEMETRY": "1", "DO_NOT_TRACK": "1", "OPENCODE_DISABLE_AUTOUPDATE": "1"}


def initialized_commands(product, env, prefix="engineering"):
    """Return the plugin skill commands a fresh headless session loads."""
    with subprocess.Popen(
        ["claude", "-p", "--input-format", "stream-json", "--output-format", "stream-json",
         "--verbose", "--setting-sources", "user", "--strict-mcp-config", "--tools", ""],
        cwd=product, env=env, text=True, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
    ) as host:
        output = queue.Queue()

        def collect():
            for line in host.stdout:
                output.put(line)
            output.put(None)

        threading.Thread(target=collect, daemon=True).start()
        host.stdin.write(json.dumps({"type": "control_request", "request_id": "init",
                                     "request": {"subtype": "initialize"}}) + "\n")
        host.stdin.flush()
        try:
            while (line := output.get(timeout=60)) is not None:
                event = json.loads(line)
                if event.get("type") == "control_response":
                    result = event["response"]["response"]
                    return sorted(command["name"] for command in result["commands"]
                                  if command["name"].startswith(prefix))
            raise AssertionError("Claude Code exited before initialising")
        finally:
            host.stdin.close()
            host.kill()


class PackageTest(unittest.TestCase):
    def check_links(self, root, boundary=None):
        """Check relative links and anchors. With a boundary, links must stay inside it."""
        boundary = (boundary or root).resolve()
        for doc in root.rglob("*.md"):
            for link in LINK.findall(FENCED_EXAMPLE.sub("", doc.read_text())):
                if "://" in link or link.startswith(("mailto:", "/")):
                    continue
                path, _, fragment = link.partition("#")
                target = (doc.parent / path).resolve() if path else doc.resolve()
                with self.subTest(document=str(doc.relative_to(root)), link=link):
                    self.assertTrue(target.is_relative_to(boundary), "link leaves its boundary")
                    self.assertTrue(target.exists())
                    if fragment and target.suffix == ".md":
                        headings = re.findall(
                            r"^#+ (.+)$", FENCED_EXAMPLE.sub("", target.read_text()), re.M
                        )
                        anchors = {
                            re.sub(r"[^a-z0-9 -]", "", title.lower()).replace(" ", "-")
                            for title in headings
                        }
                        self.assertIn(fragment, anchors)

    def test_inventory_and_manifests(self):
        marketplace = manifest(ROOT / ".claude-plugin/marketplace.json")
        version = marketplace["metadata"]["version"]
        entries = {entry["name"]: entry for entry in marketplace["plugins"]}
        self.assertEqual(list(entries), [BUNDLE, *SPECIALISTS])
        self.assertEqual({p.name for p in PLUGINS.iterdir() if p.is_dir()}, set(entries))
        found = sorted(path.parent.name for path in PLUGINS.glob("*/skills/*/SKILL.md"))
        self.assertEqual(found, sorted(SKILLS), "each skill has exactly one maintained copy")
        for name, entry in entries.items():
            with self.subTest(plugin=name):
                self.assertEqual(entry["source"], f"./plugins/{name}")
                claude = manifest(PLUGINS / name / ".claude-plugin/plugin.json")
                self.assertEqual((claude["name"], claude["version"]), (name, version))
                self.assertEqual(claude["description"], entry["description"])
                skills = list((PLUGINS / name).glob("skills/*/SKILL.md"))
                if name == BUNDLE:
                    self.assertEqual(skills, [])
                    self.assertEqual(claude["dependencies"], list(SPECIALISTS))
                else:
                    self.assertTrue(skills)
                    self.assertNotIn("dependencies", claude)
                    self.assertTrue((PLUGINS / name / "LICENSE").is_file())
                    self.assertTrue((PLUGINS / name / "LICENSE-AI-HERO").is_file())
        codex = manifest(ROOT / ".agents/plugins/marketplace.json")
        self.assertEqual(codex["name"], marketplace["name"])
        self.assertEqual([(entry["name"], entry["source"]["path"]) for entry in codex["plugins"]],
                         [(name, f"./plugins/{name}") for name in SPECIALISTS])
        for name in SPECIALISTS:
            with self.subTest(portable_manifest=name):
                portable = manifest(PLUGINS / name / "plugin.json")
                self.assertEqual(portable["$schema"], AGENT_PLUGINS_SCHEMA)
                self.assertLessEqual(portable.keys(), AGENT_PLUGINS_FIELDS)
                claude = manifest(PLUGINS / name / ".claude-plugin/plugin.json")
                for field in ("name", "version", "description", "license"):
                    self.assertEqual(portable[field], claude[field])
        self.assertFalse((PLUGINS / BUNDLE / "plugin.json").exists(), "the bundle is Claude Code only")
        notices = {(directory / "LICENSE.txt").read_text() for directory in skill_dirs().values()}
        self.assertEqual(len(notices), 1)
        notice = notices.pop()
        self.assertIn((ROOT / "LICENSE").read_text().strip(), notice)
        self.assertIn((ROOT / "LICENSE-AI-HERO").read_text().strip(), notice)
        for skill, directory in skill_dirs().items():
            with self.subTest(skill=skill):
                frontmatter = re.match(r"\A---\n(.+?)\n---\n", (directory / "SKILL.md").read_text(), re.S)
                self.assertIsNotNone(frontmatter)
                self.assertRegex(frontmatter[1], rf"(?m)^name: {skill}$")
                self.assertRegex(frontmatter[1], r"(?m)^description: \S")
                self.assertRegex(frontmatter[1], r"(?m)^license: .*LICENSE\.txt")

    def test_each_skill_is_self_contained(self):
        for skill, directory in skill_dirs().items():
            with self.subTest(skill=skill), tempfile.TemporaryDirectory() as tmp:
                # Install the skill directory alone, as a skill installer would.
                alone = shutil.copytree(directory, Path(tmp) / skill, symlinks=True)
                self.assertFalse([p for p in alone.rglob("*") if p.is_symlink()])
                self.check_links(alone)
                for document in alone.rglob("*.md"):
                    self.assertNotRegex(document.read_text(), SLASH_COMMAND, document.name)

    def test_templates_and_setup_seeds(self):
        skills = skill_dirs()
        copies = {}
        for path in PLUGINS.glob("*/skills/*/assets/**/*.md"):
            copies.setdefault(path.name, []).append(path)
        for name, paths in copies.items():
            with self.subTest(asset=name):
                self.assertEqual(len({path.read_bytes() for path in paths}), 1, "copies have drifted")
        references = {}
        for path in PLUGINS.glob("*/skills/*/references/*.md"):
            references.setdefault(path.name, []).append(path)
        for name, paths in references.items():
            if len(paths) > 1 and name not in ADAPTED_REFERENCES:
                with self.subTest(reference=name):
                    self.assertEqual(len({path.read_bytes() for path in paths}), 1, "shared reference copies have drifted")
        for name in ADAPTED_REFERENCES:
            with self.subTest(adapted_reference=name):
                self.assertGreater(len(references.get(name, [])), 1, "remove the stale exception")
        for name, producers in TEMPLATE_PRODUCERS.items():
            for skill in producers:
                with self.subTest(template=name, producer=skill):
                    template = skills[skill] / "assets" / name
                    self.assertIn("```markdown\n", template.read_text())
                    self.assertIn(f"assets/{name}", (skills[skill] / "SKILL.md").read_text()
                                  + "".join(p.read_text() for p in skills[skill].glob("references/*.md")))
        setup = skills["setup-engineering"]
        for seed in SETUP_SEEDS:
            with self.subTest(setup_seed=seed):
                self.assertTrue((setup / "assets" / f"{seed}.md").is_file())
                self.assertIn(f"assets/{seed}.md", (setup / "SKILL.md").read_text())
        # Issue templates start from the same sections as the work item the planning skills write.
        sections = lambda text: re.findall(r"^## .+$", text.split("```markdown\n", 1)[1].split("```", 1)[0], re.M)
        work_item = (skills["plan-tasks"] / "assets/work-item.md").read_text()
        seeded = (setup / "assets/issue-templates.md").read_text()
        self.assertEqual(sections(seeded), sections(work_item))
        task = seeded.split("A GitHub Task template:", 1)[1]
        self.assertEqual(sections(task), sections(work_item))
        self.assertNotIn("**Level**", work_item)

    def test_repository_documentation(self):
        self.assertEqual({p.stem for p in (ROOT / "docs/methodology").glob("*.md")}, METHODOLOGY)
        with tempfile.TemporaryDirectory() as tmp:
            top = Path(tmp)
            for document in ("README.md", "HISTORY.md", "UPSTREAM.md"):
                (top / document).symlink_to(ROOT / document)
            for document in top.iterdir():
                with self.subTest(document=document.name):
                    for link in LINK.findall(FENCED_EXAMPLE.sub("", document.read_text())):
                        path = link.partition("#")[0]
                        if path and "://" not in link and not link.startswith("mailto:"):
                            self.assertTrue((ROOT / path).exists(), link)
        self.check_links(ROOT / "docs", ROOT)

    @unittest.skipUnless(os.environ.get("ENGINEERING_TEST_CLAUDE") == "1", "opt-in host check")
    def test_claude_installs_each_plugin_without_its_source(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp).resolve()
            product = base / "product"
            product.mkdir()
            run(product, "git", "init", "-q")
            marketplace = copy_marketplace(base / "marketplace")
            snapshots = []
            for name in (*SPECIALISTS, BUNDLE):
                env = {**os.environ, "CLAUDE_CONFIG_DIR": str(base / f"host-{name}")}
                run(product, "claude", "plugin", "marketplace", "add", str(marketplace), env=env)
                run(product, "claude", "plugin", "install", f"{name}@aideon-engineering", env=env)
                installed = json.loads(run(product, "claude", "plugin", "list", "--json", env=env))
                entries = {entry["id"].split("@")[0]: entry for entry in installed
                           if entry["id"].endswith("@aideon-engineering")}
                expected = {BUNDLE, *SPECIALISTS} if name == BUNDLE else {name}
                self.assertEqual(entries.keys(), expected)
                owned = {f"{plugin}:{skill.parent.name}" for plugin in entries
                         for skill in (PLUGINS / plugin).glob("skills/*/SKILL.md")}
                with self.subTest(installation=name):
                    self.assertEqual(initialized_commands(product, env), sorted(owned), "each skill loads once")
                snapshots.append((name, entries))
            # A local marketplace must stay present to load, but installed copies must not use it.
            shutil.rmtree(marketplace)
            for name, entries in snapshots:
                with self.subTest(installation=name):
                    for plugin, entry in entries.items():
                        installed_path = Path(entry["installPath"])
                        self.assertFalse(installed_path.is_relative_to(marketplace))
                        self.check_links(installed_path)

    @unittest.skipUnless(os.environ.get("ENGINEERING_TEST_CLAUDE") == "1", "opt-in host check")
    def test_claude_upgrade_from_0_6_0(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp).resolve()
            product = base / "product"
            product.mkdir()
            run(product, "git", "init", "-q")
            marketplace = base / "marketplace"
            marketplace.mkdir()
            archive = subprocess.run(["git", "archive", "v0.6.0", ".claude-plugin", "dist"],
                                     cwd=ROOT, capture_output=True, check=True).stdout
            subprocess.run(["tar", "-x", "-C", str(marketplace)], input=archive, check=True)
            env = {**os.environ, "CLAUDE_CONFIG_DIR": str(base / "host")}
            run(product, "claude", "plugin", "marketplace", "add", str(marketplace), env=env)
            run(product, "claude", "plugin", "install", f"{BUNDLE}@aideon-engineering", env=env)
            before = initialized_commands(product, env)
            shutil.rmtree(marketplace)
            copy_marketplace(marketplace)
            run(product, "claude", "plugin", "marketplace", "update", "aideon-engineering", env=env)
            for name in (BUNDLE, *SPECIALISTS):
                run(product, "claude", "plugin", "update", f"{name}@aideon-engineering", env=env, timeout=60)
            installed = json.loads(run(product, "claude", "plugin", "list", "--json", env=env))
            version = manifest(ROOT / ".claude-plugin/marketplace.json")["metadata"]["version"]
            for entry in installed:
                if entry["id"].endswith("@aideon-engineering"):
                    with self.subTest(plugin=entry["id"]):
                        self.assertEqual(entry["version"], version)
                        self.assertFalse(entry.get("errors"))
                        self.check_links(Path(entry["installPath"]))
            after = initialized_commands(product, env)
            self.assertEqual(after, before, "0.7.0 keeps the 0.6.0 commands without duplicates")

    @unittest.skipUnless(os.environ.get("ENGINEERING_TEST_GITHUB") == "1", "opt-in network check")
    def test_claude_github_tag_pin_and_tracking(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp).resolve()
            product = base / "product"
            product.mkdir()
            run(product, "git", "init", "-q")
            tag = os.environ.get("ENGINEERING_TEST_TAG", "v0.6.0")
            for source, label in ((f"aideon-ai/engineering@{tag}", "pinned"), ("aideon-ai/engineering", "tracked")):
                with self.subTest(installation=label):
                    env = {**os.environ, "CLAUDE_CONFIG_DIR": str(base / label)}
                    run(product, "claude", "plugin", "marketplace", "add", source, env=env, timeout=120)
                    run(product, "claude", "plugin", "install", f"{BUNDLE}@aideon-engineering", env=env, timeout=120)
                    run(product, "claude", "plugin", "marketplace", "update", "aideon-engineering", env=env, timeout=120)
                    clone = next((base / label / "plugins/marketplaces").iterdir())
                    described = run(clone, "git", "describe", "--tags", "--always")
                    published = manifest(clone / ".claude-plugin/marketplace.json")["metadata"]["version"]
                    if label == "pinned":
                        self.assertEqual(described, tag)
                    installed = json.loads(run(product, "claude", "plugin", "list", "--json", env=env))
                    versions = {entry["version"] for entry in installed if entry["id"].endswith("@aideon-engineering")}
                    self.assertEqual(versions, {published})

    @unittest.skipUnless(os.environ.get("ENGINEERING_TEST_CODEX") == "1", "opt-in host check")
    def test_codex_installs_each_specialist_without_its_source(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp).resolve()
            product = base / "product"
            product.mkdir()
            run(product, "git", "init", "-q")
            marketplace = copy_marketplace(base / "marketplace")
            installed = {}
            for name in SPECIALISTS:
                env = {**os.environ, "CODEX_HOME": str(base / f"codex-{name}")}
                Path(env["CODEX_HOME"]).mkdir()
                run(product, "codex", "plugin", "marketplace", "add", str(marketplace), env=env)
                result = json.loads(run(product, "codex", "plugin", "add", f"{name}@aideon-engineering",
                                        "--json", env=env, timeout=60))
                installed[name] = (env, Path(result["installedPath"]))
            shutil.rmtree(marketplace)
            for name, (env, path) in installed.items():
                with self.subTest(plugin=name):
                    self.assertFalse(path.is_relative_to(marketplace))
                    self.check_links(path)
                    prompt = run(product, "codex", "debug", "prompt-input", "hello", env=env, timeout=60)
                    listed = set(re.findall(r"engineering-[a-z]+:[a-z-]+", prompt))
                    owned = {f"{name}:{skill.parent.name}" for skill in (PLUGINS / name).glob("skills/*/SKILL.md")}
                    self.assertEqual(listed, owned)

    @unittest.skipUnless(os.environ.get("ENGINEERING_TEST_SKILLS") == "1", "opt-in host check")
    def test_skills_installer_and_opencode_use_each_skill_alone(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp).resolve()
            env = isolated_home(base)
            marketplace = copy_marketplace(base / "marketplace", commit=True)
            product = base / "product"
            product.mkdir()
            run(product, "git", "init", "-q")
            run(product, "npx", "-y", SKILLS_CLI, "add", str(marketplace), "--skill", "*",
                "--agent", "codex", "--agent", "opencode", "--copy", "-y", env=env, timeout=300)
            shutil.rmtree(marketplace)
            installed = product / ".agents/skills"
            self.assertEqual({path.name for path in installed.iterdir()}, SKILLS)
            for skill in SKILLS:
                with self.subTest(skill=skill):
                    self.check_links(installed / skill)
                    ours = {path.relative_to(skill_dirs()[skill]) for path in skill_dirs()[skill].rglob("*")
                            if path.is_file()}
                    theirs = {path.relative_to(installed / skill) for path in (installed / skill).rglob("*")
                              if path.is_file()}
                    self.assertLessEqual(ours, theirs, "the installer copies every supporting file")
            listed = run(product, "npx", "-y", OPENCODE, "debug", "skill", env=env, timeout=300)
            found = {Path(location).parent.name for location in
                     re.findall(r'"location": "([^"]+/SKILL\.md)"', listed)}
            self.assertEqual(found & SKILLS, SKILLS)



class LifecycleTest(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve()
        self.main = self.root / "product"
        self.main.mkdir()
        run(self.main, "git", "init", "-q", "-b", "main")
        for key, value in (
            ("user.name", "Engineering fixture"),
            ("user.email", "fixture@example.invalid"),
            ("commit.gpgsign", "false"),
            ("core.hooksPath", str(self.root / "no-hooks")),
        ):
            run(self.main, "git", "config", key, value)

    def commit(self, worktree, message, **files):
        for name, content in files.items():
            file = worktree / name
            file.parent.mkdir(parents=True, exist_ok=True)
            file.write_text(content)
        run(worktree, "git", "add", "-A")
        run(worktree, "git", "commit", "-qm", message)
        return run(worktree, "git", "rev-parse", "HEAD")

    def branch(self, name, base):
        worktree = self.root / name
        run(self.main, "git", "worktree", "add", "-qb", name, str(worktree), base)
        return worktree

    def merge(self, worktree, branch):
        run(worktree, "git", "merge", "--no-ff", "--no-edit", branch)

    def test_recursive_acceptance_and_history(self):
        initial = self.commit(
            self.main,
            "Baseline",
            **{
                "domains/orders/contract.txt": "USD",
                "domains/billing/contract.txt": "USD",
                "config/checkout-currency": "USD",
                "docs/requirements.md": "REQ-001 Checkout supports USD.\n",
                "docs/adr/0001.md": "Checkout is denominated in USD.\n",
                "check_checkout.py": (
                    "from pathlib import Path\n"
                    "currency = Path('config/checkout-currency').read_text()\n"
                    "assert all(file.read_text() == currency for file in "
                    "Path('domains').glob('*/contract.txt'))\n"
                    "assert f'supports {currency}.' in Path('docs/requirements.md').read_text()\n"
                ),
            },
        )
        epic = self.branch("epic", "main")
        feature = self.branch("feature", "epic")
        orders = self.branch("orders", "feature")
        billing = self.branch("billing", "feature")
        orders_head = self.commit(orders, "Order amounts in AUD", **{"domains/orders/contract.txt": "AUD"})
        self.commit(billing, "Billing amounts in AUD", **{"domains/billing/contract.txt": "AUD"})
        self.assertEqual(run(billing, "git", "merge-base", "billing", "orders"), initial)
        self.assertEqual(run(orders, "git", "diff", "--name-only", "feature...orders"), "domains/orders/contract.txt")
        self.assertEqual(run(billing, "git", "diff", "--name-only", "feature...billing"), "domains/billing/contract.txt")

        self.merge(feature, "orders")
        self.assertEqual(run(orders, "git", "rev-parse", "HEAD"), orders_head)
        self.assertNotEqual(run(feature, "git", "rev-parse", "HEAD"), initial)
        self.merge(feature, "billing")
        run(feature, sys.executable, "check_checkout.py", expected_status=1)
        failed = run(feature, "git", "rev-parse", "HEAD")
        self.assertEqual(run(self.main, "git", "rev-parse", "HEAD"), initial)

        remediation = self.branch("remediation", "feature")
        (remediation / "docs/adr/0001.md").unlink()
        self.commit(
            remediation,
            "Apply AUD contract to checkout",
            **{
                "config/checkout-currency": "AUD",
                "docs/requirements.md": "REQ-001 Checkout supports AUD.\n",
                "docs/adr/0002.md": f"Checkout is denominated in AUD. Supersedes {initial}:docs/adr/0001.md.\n",
            },
        )
        self.assertEqual(run(remediation, "git", "rev-parse", "HEAD^"), failed)
        self.merge(feature, "remediation")
        run(feature, sys.executable, "check_checkout.py")
        self.merge(epic, "feature")
        run(epic, sys.executable, "check_checkout.py")
        self.merge(self.main, "epic")

        for name in ("orders", "billing", "remediation", "feature", "epic"):
            run(self.main, "git", "worktree", "remove", str(self.root / name))
            run(self.main, "git", "branch", "-d", name)

        accepted = run(self.main, "git", "rev-parse", "HEAD")
        with tempfile.TemporaryDirectory(dir=self.root) as tmp:
            verification = Path(tmp) / "verify"
            run(self.main, "git", "worktree", "add", "-q", "--detach", str(verification), accepted)
            run(verification, sys.executable, "check_checkout.py")
            self.assertEqual(run(verification, "git", "status", "--porcelain"), "")
            run(self.main, "git", "worktree", "remove", str(verification))
        self.assertEqual(run(self.main, "git", "rev-parse", "HEAD"), accepted)
        self.assertFalse((self.main / "docs/adr/0001.md").exists())
        self.assertEqual(run(self.main, "git", "show", f"{initial}:docs/adr/0001.md"), "Checkout is denominated in USD.")
        self.assertEqual(run(self.main, "git", "branch", "--format=%(refname:short)"), "main")

    def check_temporary_adr(self, strategy):
        path = "docs/adr/0041.md"
        original_text = "Use separate worktrees for Orders and Billing."
        initial = self.commit(self.main, "Baseline", **{"README.md": "Checkout\n"})
        epic = self.branch("temporary-epic", initial)
        child = self.branch("temporary-child", "temporary-epic")
        original = self.commit(child, "Record decision", **{path: original_text + "\n"})
        self.merge(epic, "temporary-child")
        (epic / path).unlink()
        link = f"{original}:{path}"
        self.commit(
            epic,
            "Supersede decision within the Epic",
            **{"docs/adr/0042.md": f"Use a shared contract. Supersedes {link}.\n"},
        )
        self.commit(self.main, "Advance receiving branch", **{"CHANGELOG.md": "Latest\n"})

        if strategy == "merge":
            self.merge(self.main, "temporary-epic")
        elif strategy == "squash":
            run(self.main, "git", "merge", "--squash", "temporary-epic")
            run(self.main, "git", "commit", "-qm", "Accept Epic as a squash")
        else:
            run(epic, "git", "rebase", "main")
            run(self.main, "git", "merge", "--ff-only", "temporary-epic")

        history = run(self.main, "git", "rev-list", "main").splitlines()
        if strategy == "merge":
            self.assertIn(original, history)
        else:
            self.assertNotIn(original, history)
            # The superseding ADR names the original SHA. Keep that exact
            # revision even if a rebase has replayed the file under a new SHA.
            run(self.main, "git", "tag", "history/adr-0041", original)
        created = run(self.main, "git", "log", "--diff-filter=A", "--format=%H", "main", "--", path)
        if strategy == "squash":
            self.assertEqual(created, "")
        elif strategy == "rebase":
            self.assertIn(created, history)
            self.assertNotEqual(created, original)
            self.assertEqual(run(self.main, "git", "show", f"{created}:{path}"), original_text)

        for branch in ("temporary-child", "temporary-epic"):
            run(self.main, "git", "worktree", "remove", str(self.root / branch))
            run(self.main, "git", "branch", "-D", branch)
        self.assertEqual(run(self.main, "git", "branch", "--format=%(refname:short)"), "main")

        if strategy != "merge":
            branch_only = self.root / "branch-only"
            run(self.root, "git", "clone", "-q", "--no-local", "--no-tags", str(self.main), str(branch_only))
            run(branch_only, "git", "cat-file", "-e", original, expected_status=1)

        fresh = self.root / "fresh"
        run(self.root, "git", "clone", "-q", "--no-local", str(self.main), str(fresh))
        self.assertFalse((fresh / path).exists())
        self.assertIn(link, (fresh / "docs/adr/0042.md").read_text())
        self.assertIn(original, run(fresh, "git", "rev-list", "--all").splitlines())
        self.assertEqual(run(fresh, "git", "show", link), original_text)
        if strategy != "merge":
            self.assertEqual(run(fresh, "git", "rev-parse", "history/adr-0041"), original)

    def test_temporary_adr_survives_merge_commit(self):
        self.check_temporary_adr("merge")

    def test_temporary_adr_survives_squash_with_retained_ref(self):
        self.check_temporary_adr("squash")

    def test_temporary_adr_original_sha_survives_rebase_with_retained_ref(self):
        self.check_temporary_adr("rebase")

    def test_local_review_and_tracker_recovery_across_worktrees(self):
        baseline = self.commit(
            self.main, "Configure a shared board",
            **{
                "AGENTS.md": "[Board](docs/agents/issue-tracker.md)\n",
                "docs/agents/issue-tracker.md": "Use the shared board beside the product.\n",
            },
        )
        board = self.root / "shared-board"
        reviews = self.root / "review-records"
        board.mkdir()
        reviews.mkdir()
        task = board / "WK-17.md"
        task.write_text(
            "# Add fixture output\n\nStatus: ready\nReceiving branch: parent\n"
            "Criterion: the output file contains the proposed text.\n"
        )
        parent = self.branch("parent", baseline)
        child = self.branch("child", "parent")
        for worktree in (child, parent):
            self.assertIn("shared board", (worktree / "docs/agents/issue-tracker.md").read_text())
            self.assertEqual(worktree.parent / "shared-board/WK-17.md", task)
        task.write_text(task.read_text().replace("ready", "claimed by child"))
        self.assertIn("claimed by child", (parent.parent / "shared-board/WK-17.md").read_text())

        head = self.commit(child, "Add scoped output", **{"output.txt": "proposed text\n"})
        review = reviews / "review-71.md"
        review.write_text(f"Work: WK-17\nHead: {head}\nReceiving: parent at {baseline}\n")
        self.assertIn("proposed text", run(parent, "git", "show", f"{head}:output.txt"))
        advanced = self.commit(parent, "Advance receiving branch", **{"README.md": "Current\n"})
        self.assertNotIn(advanced, review.read_text())
        review.write_text(f"Work: WK-17\nHead: {head}\nReceiving: parent at {advanced}\n")
        self.merge(parent, "child")
        accepted = run(parent, "git", "rev-parse", "HEAD")
        review.write_text(review.read_text() + f"Accepted by receiving owner at {accepted}\n")
        run(self.main, "git", "worktree", "remove", str(child))
        run(parent, "git", "branch", "-d", "child")

        # Simulated tracker write failure leaves the work record unchanged.
        # Resume in a fresh checkout by reading Git and the durable review.
        self.assertIn("claimed", task.read_text())
        resumed = self.branch("resume", "parent")
        self.assertEqual(run(resumed, "git", "rev-parse", "HEAD"), accepted)
        run(resumed, "git", "merge-base", "--is-ancestor", head, "parent")
        self.assertIn(accepted, review.read_text())
        self.assertEqual((resumed / "output.txt").read_text(), "proposed text\n")
        accepted_record = task.read_text().replace("claimed by child", "accepted")
        task.write_text(accepted_record + f"Review: {review.as_uri()}\n")
        self.assertEqual(run(resumed, "git", "rev-parse", "parent"), accepted)
        self.assertIn("Status: accepted", task.read_text())
        self.assertEqual(run(self.main, "git", "rev-parse", "main"), baseline)


if __name__ == "__main__":
    unittest.main()
