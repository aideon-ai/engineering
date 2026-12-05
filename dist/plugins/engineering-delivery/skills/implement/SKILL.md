---
name: implement
description: Execute an actionable engineering issue in an isolated worktree and hand off a change request or evidence.
---

When a destination skill belongs to another package, hand off the work if that skill is unavailable. See [workflow transitions](../../references/principles.md#workflow-transitions).

# Implement

1. Resolve the supplied work item using tracker guidance as needed. Read the relevant domain, Git workflow and verification guidance. Check the [actionable Task inputs](../../templates/work/work-item.md#task): intended outcome, owned scope, criteria and expected evidence, plus applicable requirements and prerequisite outcomes. Open the applicable section of any linked originating proposal. Confirm the receiving branch for repository changes. Accept equivalent native fields and links. Resolve only missing inputs that affect the work. For evidence-only work, use `/engineering-assurance:verify` or `/engineering-assurance:code-review` and the [evidence-only handoff](../../references/git-lifecycle.md#evidence-only-work).
2. Establish or resume the worktree using the [Git lifecycle](../../references/git-lifecycle.md). Where test-first is feasible, choose one behaviour and run a targeted check at the agreed seam when specified against the unchanged implementation. Confirm it fails for the expected reason before editing the implementation. Use [TDD](../tdd/SKILL.md) for substantial behaviour or difficult regressions. Use the [developer testing loop](../../references/verification.md#developer-testing-loop) for test selection, exceptions, further increments and refactoring.
3. Before editing code that changes observable behaviour, confirm the expected results and applicable business rules, even for small changes. If the change requires choosing an unstated rule, preserve any valid failing check and leave the affected behaviour unchanged. Return the decision to the requirements or decision owner. Route public interface decisions to the domain design owner and scope changes to the parent owner. Resume affected work when the decision is recorded.
4. Reconcile affected code, tests and [current documentation](../../references/documentation-model.md). Run inexpensive, relevant checks after meaningful increments. Run configured final checks for this scope. Compare every changed or new path with the issue scope. Route needed changes to shared files or other domains to the parent owner and record the revision, evidence and gaps.
5. Submit the [change request](../../templates/delivery/change-request.md) through the configured review workflow using the [Git lifecycle](../../references/git-lifecycle.md#submit-accept-and-close). Hand off the issue, receiving branch and developer evidence. Resume in response to specific remediation.
