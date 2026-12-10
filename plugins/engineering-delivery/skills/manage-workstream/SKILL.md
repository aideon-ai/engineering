---
name: manage-workstream
description: Advance or resume delivery across dependent issues, independent sessions and recursive Git integration.
disable-model-invocation: true
license: MIT. See LICENSE.txt for the Engineering and AI Hero notices.
---

# Manage a workstream

Open the work tracker and Git workflow guidance. Use the [workstream Git lifecycle](references/git-lifecycle.md) and [coordination rules](references/coordination.md). Start from a tracked parent work item or a specification linked to delivery work. Agree one assignment owner for the workstream. Assignees, claim comments and branch names communicate ownership but do not provide atomic locking. If another manager is assigning this work or ownership is unclear, settle it before assigning.

## Reconstruct the state

Read the parent outcome, its branch and receiving branch, issues and dependency edges, open and merged change requests, checks and review results. Resolve current Git refs, fetching when a remote is configured. When resuming, corroborate ownership and earlier decisions from those records. Inspect local worktrees when relevant and accessible.

| State | Next action |
| --- | --- |
| Ready and unowned | Confirm scope, expected evidence, branch base and shared-resource ownership. Check that prerequisites supplied the needed contract, accepted change or evidence. |
| Owned or in progress | Use the recorded owner, branch and change request to avoid duplicate work. Where sessions share a tracker identity, look for an issue comment or work reference that distinguishes them. |
| Blocked | Identify the missing input and responsible issue or owner. Check the disposition of closed blockers, including rejection, reversion or invalidation. |
| Change request ready for assurance | Route it for independent assurance to the `code-review` and `verify` skills in Engineering Assurance (`engineering-assurance`) with issue, head, receiving state and criteria. |
| Evidence-only issue ready | Assign the appropriate reviewer or verifier. Route the result to the receiving owner under [evidence-only work](references/git-lifecycle.md#evidence-only-work). |
| Current findings and evidence support acceptance | Hand off to the `integrate` skill in Engineering Assurance to accept the change request, or proceed through it as receiving owner if authorised. Supply the change request, work item, receiving branch and current findings and evidence. Confirm merge and disposition before treating the dependency as satisfied. |
| Merged with a tracker update outstanding | Hand the confirmed merge reference and intended disposition to the `integrate` skill in Engineering Assurance to recover the accepted merge and complete the pending tracker update. |
| Parent with required children still open | Continue with the ready children. Record an unmet parent criterion as incomplete and keep going. |
| Every required child of a parent accepted | Route the parent work item and current parent revision to the `integrate` skill in Engineering Assurance to integrate the parent, for combined verification and the next receiving-level handoff. |
| Combined outcome fails | Hand the failing parent revision and check to the `integrate` skill in Engineering Assurance to record them. Follow the [rule for a failed parent integration](references/git-lifecycle.md#when-work-changes). Route unmerged defects to their authors. For a change to the combined state, coordinate a remediation Task based on the failing parent. Rerun affected checks after acceptance. |

Use [evidence validity](references/coordination.md#evidence-validity) when a head, base, contract or criterion changes. Obtain fresh assessment where applicability cannot be established.

## Advance and repeat

1. Re-read the issue, ownership and relevant branches or change requests before recording an assignment. Resolve overlaps or assign a shared prerequisite as described in the [overlap rules](references/coordination.md#overlaps-and-shared-prerequisites). Once an assignment is authorised and made, record the claim on the issue with its work branch and session reference when available. A proposed assignment remains unclaimed. Include a worktree identifier only when it helps someone resume. Use repository conventions for releasing or transferring ownership.
2. Use the [handoff structure](assets/handoff-and-integration.md#session-or-workstream-handoff). Give each implementer a work item that meets the [assignment readiness](references/coordination.md#assignment-readiness) inputs, the receiving branch, applicable baseline, contract or dependency links and verification target. If several assignments use the same investigation, link one durable findings record with baseline, checks and limitations. Reassess applicability when the baseline or contract changes. In **manual mode**, present the actionable issues and assignments for the user to distribute to independent sessions. In **delegated mode**, when authorised and supported, record each assignment and open an independent session for the required activity, using the `implement` skill for repository changes. If dispatch fails, mark that state so the work can be reassigned. In **resumed mode**, reconstruct the state first, then select the available manual or delegated route.
3. Act on assurance, acceptance and integration handoffs while implementation proceeds. Recompute what can advance after an assignment, merge, changed dependency or new evidence. Use the [workstream Git lifecycle](references/git-lifecycle.md) for base advancement, remediation, upward integration and evidence-only closure.
4. End when the outcome is accepted at its receiving level or the next advance depends on an external event, permission or human decision. Report what advanced and who or what is next. Persist material handoffs on the relevant issue or change request so another management session can resume. If a destination skill is unavailable, return the handoff for a separate session.
