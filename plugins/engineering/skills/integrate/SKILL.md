---
name: integrate
description: Accept and combine child PRs into a parent branch, verify the combined outcome, and prepare the parent PR or remediation work.
---

# Integrate

1. Read the parent issue, required child work, dependencies and acceptance criteria. Identify the parent branch and its receiving branch using the [Git lifecycle](../../references/git-lifecycle.md#parent-integration). Confirm the integration order and classify child work as pending, ready for acceptance or already accepted.
2. For each ready child, confirm its target and current review and verification evidence. Use [code-review](../code-review/SKILL.md) and [verify](../verify/SKILL.md) for independent assessment when needed. Consult the [responsibility boundaries](../../references/principles.md#assign-responsibilities) if ownership is unclear. With receiving-owner authority, accept and merge eligible children and record closure according to the [Git lifecycle](../../references/git-lifecycle.md#submit-accept-and-close). Return blockers to their authors.
3. Verify the combined state at the parent scope. Check interface compatibility and reconcile code, tests and documentation. If additional repository changes need tracking, define an integration or remediation Task through [plan-tasks](../plan-tasks/SKILL.md) and apply the [failure rules](../../references/git-lifecycle.md#when-work-changes). Record the failing revision and resume after affected checks pass.
4. When required children are accepted and the parent outcome has current evidence, submit the parent PR to its receiving branch. Include links to the parent issue, child changes and combined evidence. Hand off for review and acceptance at that level. If acting at a consolidation point, report the current parent revision, evidence and remaining work.
