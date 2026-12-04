---
name: implement
description: Execute an actionable engineering issue in an isolated worktree and hand off a PR or evidence.
---

# Implement

1. Read the issue, relevant parent outcomes and linked requirements or domain contracts. Identify the scope, expected evidence, dependencies and declared receiving branch. Report a blocker if the work cannot proceed within the agreed scope. If the issue calls only for evidence, use [verify](../verify/SKILL.md) or [code-review](../code-review/SKILL.md) and follow the [evidence-only handoff](../../references/git-lifecycle.md#evidence-only-work).
2. Establish or resume the branch and worktree using the [Git lifecycle](../../references/git-lifecycle.md). Check the base and working tree before editing. Implement verifiable increments. For behavioural changes, use tests at the public interface where practical, starting with a regression for a defect. If scope or a shared contract changes, update the work record and resolve dependencies before continuing.
3. Reconcile affected code, tests and [current documentation](../../references/documentation-model.md). Run the checks required by the issue and repository. Compare every changed or newly created path with the issue scope before preparing the PR. Route needed changes to shared files or other domains back to the parent owner. Record developer evidence and remaining gaps.
4. Submit the PR using the [Git lifecycle](../../references/git-lifecycle.md#submit-accept-and-close). Hand off the PR, receiving branch, issue and developer evidence for independent assessment. Resume when a specific remediation request comes back.
