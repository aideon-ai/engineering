---
name: integrate
description: Accept a reviewed PR into its receiving branch, or integrate child changes and prepare a verified parent PR.
---

# Integrate

## Accept a PR

1. Start with the PR, issue, declared receiving branch and acceptance criteria. Confirm receiving-owner authority. Inspect the current diff and verify that [review and verification evidence](../../references/verification.md#evidence-validity) applies to the head and receiving state. Obtain missing assessment through [code-review](../code-review/SKILL.md) or [verify](../verify/SKILL.md).
2. Return any blocker to the author or parent owner with the affected criterion and revision. If scope, findings, evidence and repository checks support acceptance, merge and record closure using the [Git lifecycle](../../references/git-lifecycle.md#submit-accept-and-close). This applies to standalone, child and parent PRs.

## Integrate a parent

1. Read the parent issue, dependencies and required child work. Identify the parent branch and its receiving branch. Accept eligible child PRs in dependency order using the steps above, then verify the combined state against the parent criteria.
2. Reconcile interfaces, code, tests and documents. When combined verification fails, record the failing revision and reproduction. Use the [failure rules](../../references/git-lifecycle.md#when-work-changes) to return unmerged work to its author or track a remediation Task on the parent. Repeat affected checks.
3. When required child work is accepted and parent criteria have current evidence, submit the parent PR to its receiving branch with links to children and evidence. Hand off for review and acceptance at that level. At a consolidation point, report the parent revision and remaining work.
