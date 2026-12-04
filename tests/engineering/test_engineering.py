"""Check the distributable package and exercise the recursive Git lifecycle."""

import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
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
                        headings = re.findall(r"^#+ (.+)$", target.read_text(), re.M)
                        anchors = {
                            re.sub(r"[^a-z0-9 -]", "", title.lower()).replace(" ", "-")
                            for title in headings
                        }
                        self.assertIn(fragment, anchors)

    def test_marketplace_entry_and_relocated_package(self):
        manifest = json.loads((ROOT / ".claude-plugin/marketplace.json").read_text())
        entries = [entry for entry in manifest["plugins"] if entry["name"] == "engineering"]
        self.assertEqual(len(entries), 1)
        self.assertEqual((ROOT / entries[0]["source"]).resolve(), PLUGIN)
        with tempfile.TemporaryDirectory() as tmp:
            self.check_package(shutil.copytree(PLUGIN, Path(tmp) / "installed-engineering"))

    @unittest.skipUnless(os.environ.get("ENGINEERING_TEST_CLAUDE") == "1", "opt-in host check")
    def test_claude_marketplace_install_from_product_checkout(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp).resolve()
            product = base / "product"
            product.mkdir()
            run(product, "git", "init", "-q")
            # Use a staged snapshot for local validation. Production installs use GitHub.
            marketplace = base / "marketplace"
            marketplace.mkdir()
            shutil.copytree(ROOT / ".claude-plugin", marketplace / ".claude-plugin")
            shutil.copytree(PLUGIN, marketplace / "plugins" / "engineering")
            env = {**os.environ, "CLAUDE_CONFIG_DIR": str(base / "claude")}
            run(product, "claude", "plugin", "marketplace", "add", str(marketplace), env=env)
            run(product, "claude", "plugin", "install", "engineering@jolyon-skills", env=env)
            installed = run(product, "claude", "plugin", "list", "--json", env=env)
            entries = [entry for entry in json.loads(installed) if not entry["id"].endswith("@builtin")]
            self.assertEqual([entry["id"] for entry in entries], ["engineering@jolyon-skills"])
            installed_path = Path(entries[0]["installPath"])
            self.assertNotEqual(installed_path.resolve(), PLUGIN)
            self.assertNotEqual(installed_path.resolve(), marketplace / "plugins" / "engineering")
            self.assertFalse(installed_path.is_relative_to(product))
            shutil.rmtree(marketplace)
            self.check_package(installed_path)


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


if __name__ == "__main__":
    unittest.main()
