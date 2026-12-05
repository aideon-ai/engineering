"""Check the distributable package and exercise the recursive Git lifecycle."""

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
PLUGIN = ROOT / "plugins" / "engineering"
SKILLS = {
    "intake", "specify", "plan-epics", "plan-features", "define-stories",
    "plan-tasks", "design-domains", "implement", "code-review", "verify", "integrate",
    "engineering-guide", "setup-engineering", "triage", "grilling", "grill-me",
    "grill-with-docs", "wayfinder", "research", "prototype", "diagnosing-bugs",
    "improve-codebase-architecture", "manage-workstream", "tdd", "handoff",
    "writing-for-agents", "retro", "to-questionnaire",
}
REFERENCES = {
    "principles", "work-model", "domain-model", "documentation-model",
    "git-lifecycle", "verification",
}
TEMPLATE_HANDOFFS = {
    "requirements/proposed-specification.md": ("specify", "grill-with-docs", "plan-epics"),
    "requirements/current-requirements.md": ("define-stories",),
    "architecture/domain-and-interface.md": ("design-domains", "plan-features"),
    "architecture/glossary-and-adr.md": ("design-domains",),
    "work/work-item.md": ("plan-tasks", "implement", "code-review", "verify"),
    "delivery/change-request.md": ("implement", "code-review", "integrate"),
    "delivery/review-and-verification.md": ("verify", "code-review", "integrate"),
    "delivery/handoff-and-integration.md": ("handoff", "manage-workstream", "integrate"),
}
SETUP_SEEDS = (
    "agent-entry-point", "issue-tracker-github", "issue-tracker-gitlab",
    "issue-tracker-local", "issue-tracker-other", "triage-labels",
    "git-workflow", "domain", "verification",
)
FENCED_EXAMPLE = re.compile(r"^```[^\n]*\n.*?^```[ \t]*$", re.M | re.S)
LINK = re.compile(r"]\(([^\s()]+)\)")


def run(cwd, *args, env=None, expected_status=0):
    result = subprocess.run(
        args, cwd=cwd, env=env, text=True, capture_output=True, timeout=30, check=False
    )
    if result.returncode != expected_status:
        raise AssertionError(
            f"{args} returned {result.returncode}, expected {expected_status}\n"
            f"{result.stdout}{result.stderr}"
        )
    return result.stdout.strip()


class PackageTest(unittest.TestCase):
    def check_package(self, package):
        manifest = json.loads((package / ".claude-plugin/plugin.json").read_text())
        self.assertEqual(manifest["name"], "engineering")
        self.assertFalse({"dependencies", "hooks", "mcpServers"} & manifest.keys())
        skills = list(package.glob("skills/*/SKILL.md"))
        self.assertEqual({skill.parent.name for skill in skills}, SKILLS)
        self.assertEqual(
            {ref.stem for ref in (package / "references").glob("*.md")},
            REFERENCES,
        )
        for skill in skills:
            with self.subTest(skill=skill.parent.name):
                frontmatter = re.match(r"\A---\n(.+?)\n---\n", skill.read_text(), re.S)
                self.assertIsNotNone(frontmatter)
                self.assertRegex(frontmatter[1], rf"(?m)^name: {skill.parent.name}$")
                self.assertRegex(frontmatter[1], r"(?m)^description: \S")
        for name, consumers in TEMPLATE_HANDOFFS.items():
            with self.subTest(template=name):
                self.assertIn("```markdown\n", (package / "templates" / name).read_text())
                for skill in consumers:
                    self.assertIn(
                        f"../../templates/{name}",
                        (package / "skills" / skill / "SKILL.md").read_text(),
                    )
        setup = package / "skills/setup-engineering"
        for seed in SETUP_SEEDS:
            with self.subTest(setup_seed=seed):
                self.assertTrue((setup / "templates" / f"{seed}.md").is_file())
                self.assertIn(f"templates/{seed}.md", (setup / "SKILL.md").read_text())
        self.check_links(package)

    def check_links(self, package):
        for doc in package.rglob("*.md"):
            for link in LINK.findall(FENCED_EXAMPLE.sub("", doc.read_text())):
                if "://" in link or link.startswith("mailto:"):
                    continue
                path, _, fragment = link.partition("#")
                target = (doc.parent / path).resolve() if path else doc.resolve()
                with self.subTest(document=doc.relative_to(package), link=link):
                    self.assertTrue(target.is_relative_to(package.resolve()))
                    self.assertTrue(target.is_file())
                    if fragment:
                        headings = re.findall(
                            r"^#+ (.+)$", FENCED_EXAMPLE.sub("", target.read_text()), re.M
                        )
                        anchors = {
                            re.sub(r"[^a-z0-9 -]", "", title.lower()).replace(" ", "-")
                            for title in headings
                        }
                        self.assertIn(fragment, anchors)

    def test_marketplace_entry_and_relocated_package(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.check_package(shutil.copytree(PLUGIN, Path(tmp) / "installed-engineering"))
        run(ROOT, sys.executable, "scripts/package_plugins.py", "--check")
        manifest = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text())
        inventory = json.loads((ROOT / "skills.json").read_text())
        version = manifest["metadata"]["version"]
        packages = {entry["name"]: ROOT / entry["source"] for entry in manifest["plugins"]}
        self.assertEqual(packages.keys(), inventory.keys() | {"engineering"})
        seen = []
        for name, package in packages.items():
            with self.subTest(package=name), tempfile.TemporaryDirectory() as tmp:
                relocated = shutil.copytree(package, Path(tmp) / name)
                descriptor = json.loads((relocated / ".claude-plugin/plugin.json").read_text())
                self.assertEqual(descriptor["name"], name)
                self.assertEqual(descriptor["version"], version)
                skills = sorted(path.parent.name for path in relocated.rglob("SKILL.md"))
                if name == "engineering":
                    self.assertEqual(skills, [])
                    self.assertEqual(descriptor["dependencies"],
                                     [{"name": plugin, "version": version} for plugin in inventory])
                else:
                    self.assertEqual(skills, sorted(inventory[name]["skills"]))
                    self.assertNotIn("dependencies", descriptor)
                    self.assertEqual({ref.stem for ref in (relocated / "references").glob("*.md")}, REFERENCES)
                    self.assertTrue((relocated / "LICENSE-AI-HERO").is_file())
                    seen.extend(skills)
                self.check_links(relocated)
        self.assertEqual(sorted(seen), sorted(SKILLS))
        triage = packages["engineering-core"] / "skills/triage"
        for document in triage.glob("*.md"):
            self.assertNotIn("`/triage`", document.read_text(), document.name)

    @unittest.skipUnless(os.environ.get("ENGINEERING_TEST_CLAUDE") == "1", "opt-in host check")
    def test_claude_marketplace_install_from_product_checkout(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp).resolve()
            product = base / "product"
            product.mkdir()
            run(product, "git", "init", "-q")
            marketplace = base / "marketplace"
            marketplace.mkdir()
            shutil.copytree(ROOT / ".claude-plugin", marketplace / ".claude-plugin")
            shutil.copytree(ROOT / "dist", marketplace / "dist")
            inventory = json.loads((ROOT / "skills.json").read_text())
            snapshots = []
            for name in (*inventory, "engineering"):
                env = {**os.environ, "CLAUDE_CONFIG_DIR": str(base / f"host-{name}")}
                run(product, "claude", "plugin", "marketplace", "add", str(marketplace), env=env)
                run(product, "claude", "plugin", "install", f"{name}@aideon-engineering", env=env)
                installed = run(product, "claude", "plugin", "list", "--json", env=env)
                entries = {entry["id"].split("@")[0]: entry for entry in json.loads(installed)
                           if entry["id"].endswith("@aideon-engineering")}
                self.assertEqual(entries.keys(), (inventory.keys() | {name}) if name == "engineering" else {name})
                snapshots.extend(entries.items())
            shutil.rmtree(marketplace)
            for name, entry in snapshots:
                installed_path = Path(entry["installPath"])
                self.assertFalse(installed_path.is_relative_to(product))
                self.assertFalse(installed_path.is_relative_to(marketplace))
                self.assertEqual(
                    sorted(path.parent.name for path in installed_path.rglob("SKILL.md")),
                    sorted(inventory.get(name, {}).get("skills", [])),
                )
                self.check_links(installed_path)

    @unittest.skipUnless(os.environ.get("ENGINEERING_TEST_CLAUDE") == "1", "opt-in host check")
    def test_claude_upgrade_replaces_skill_namespace(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp).resolve()
            product = base / "product"
            product.mkdir()
            run(product, "git", "init", "-q")
            marketplace = base / "marketplace"
            marketplace.mkdir()
            shutil.copytree(PLUGIN, marketplace / "plugins" / "engineering")
            manifest_path = marketplace / ".claude-plugin" / "marketplace.json"
            manifest_path.parent.mkdir()
            manifest_path.write_text(json.dumps({
                "name": "aideon-engineering", "owner": {"name": "Aideon AI"},
                "plugins": [{"name": "engineering", "source": "./plugins/engineering"}],
            }))
            env = {**os.environ, "CLAUDE_CONFIG_DIR": str(base / "host")}
            run(product, "claude", "plugin", "marketplace", "add", str(marketplace), env=env)
            run(product, "claude", "plugin", "install", "engineering@aideon-engineering", env=env)

            # The control stream uses the same plugin reload operation as the
            # interactive command. It does not submit a prompt or need credentials.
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

                reader = threading.Thread(target=collect, daemon=True)
                reader.start()

                def commands(operation):
                    host.stdin.write(json.dumps({
                        "type": "control_request", "request_id": operation,
                        "request": {"subtype": operation},
                    }) + "\n")
                    host.stdin.flush()
                    while (line := output.get(timeout=30)) is not None:
                        event = json.loads(line)
                        if event.get("type") == "control_response":
                            response = event["response"]
                            self.assertEqual(response["request_id"], operation)
                            self.assertEqual(response["subtype"], "success", response)
                            result = response["response"]
                            self.assertEqual(result.get("error_count", 0), 0, result)
                            return {command["name"] for command in result["commands"]
                                    if command["name"].startswith("engineering")}
                    self.fail(f"Claude Code exited during {operation}")

                try:
                    self.assertEqual(commands("initialize"), {f"engineering:{skill}" for skill in SKILLS})
                    shutil.copytree(ROOT / "dist", marketplace / "dist")
                    shutil.copyfile(ROOT / ".claude-plugin" / "marketplace.json", manifest_path)
                    run(product, "claude", "plugin", "marketplace", "update", "aideon-engineering", env=env)
                    run(product, "claude", "plugin", "update", "engineering@aideon-engineering", env=env)
                    inventory = json.loads((ROOT / "skills.json").read_text())
                    self.assertEqual(commands("reload_plugins"), {
                        f"{plugin}:{skill}" for plugin, group in inventory.items() for skill in group["skills"]
                    })
                finally:
                    host.stdin.close()
                    try:
                        host.wait(timeout=5)
                    except subprocess.TimeoutExpired:
                        host.kill()
                    reader.join(timeout=5)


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
