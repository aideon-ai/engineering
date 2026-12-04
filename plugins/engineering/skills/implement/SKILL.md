---
name: implement
description: Execute an actionable engineering issue in an isolated worktree and hand off a PR or evidence.
---

# Implement

1. Read the issue, relevant parent outcomes and linked requirements or contracts. Identify scope, prerequisites, expected evidence and receiving branch. For evidence-only work, use [verify](../verify/SKILL.md) or [code-review](../code-review/SKILL.md) and the [evidence-only handoff](../../references/git-lifecycle.md#evidence-only-work).
2. Establish or resume the worktree using the [Git lifecycle](../../references/git-lifecycle.md). Where test-first is feasible, choose one behaviour and run a targeted check against the unchanged implementation. Confirm it fails for the expected reason before editing the implementation. Use [TDD](../tdd/SKILL.md) for substantial behaviour or difficult regressions. Use the [developer testing loop](../../references/verification.md#developer-testing-loop) for test selection, exceptions, further increments and refactoring.
3. Before editing code that changes observable behaviour, confirm the expected results and applicable business rules, even for small changes. If the change requires choosing an unstated rule, preserve any valid failing check and leave the affected behaviour unchanged. Return the decision to the requirements or decision owner. Route public interface decisions to the domain design owner and scope changes to the parent owner. Resume affected work when the decision is recorded.
4. Reconcile affected code, tests and [current documentation](../../references/documentation-model.md). Run scoped and required checks. Compare every changed or new path with the issue scope. Route needed changes to shared files or other domains to the parent owner and record the revision, evidence and gaps.
5. Submit the PR using the [Git lifecycle](../../references/git-lifecycle.md#submit-accept-and-close). Hand off the issue, receiving branch and developer evidence. Resume in response to specific remediation.
