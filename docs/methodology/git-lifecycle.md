# Git lifecycle

## Establish execution

A repository-changing work item has an isolated worktree and an issue branch based on its declared receiving branch. Use the project default for root work unless another destination is agreed. For child work, use the parent branch. Establish a reachable parent branch before children need to branch from it. Use repository naming conventions, or use a unique name such as `work/123-short-description`. Record the receiving branch with the work, and confirm it before creating or retargeting a change request.

Read current Git refs before choosing a base. Fetch from the authoritative remote where one is configured. Reuse a work item's existing branch and worktree when resuming, after checking for pending changes and other active authors. Integrate progressively so that worktrees and branches are short-lived. Remove them only after checking for unpublished work, dependencies on the ref and required [historical records](documentation-model.md#architectural-decisions-and-history).

## Submit, accept and close

Use the configured Git workflow to make the change available, request review, capture acceptance and confirm the merge. A change request can be a hosted review or a durable record with a reachable branch or reviewable patch, the head revision, receiving branch and examined base.

1. The author verifies the scoped change, reconciles code, tests and documentation, makes the branch available and submits the [change request](../../plugins/engineering-delivery/skills/implement/assets/change-request.md). The author hands off at submission and resumes if remediation is requested. Refresh the change description, scope and evidence when the candidate changes.
2. The receiving owner inspects the change and obtains appropriate [verification](verification.md), including verification of the candidate merge state where relevant. Record the acceptance decision and evidence in the configured review or work record. A durable Markdown record can supply this when the review tool has no native acceptance facility.
3. Merge into the declared receiving branch using the allowed strategy and retention policy. Confirm the actual merge and definition of done before updating the work item's disposition. Use explicit closure when review and tracking are separate or native closure does not correspond to the receiving branch and acceptance.
4. Link the merge and acceptance decision from the work item where the native record does not establish both. If the tracker update fails after a merge, recover the intended disposition and use the review record and Git to confirm the accepted result on the declared receiving branch. For squash or rebase, use the recorded landed revision when the original head is no longer an ancestor. Check the current tracker state and complete only the outstanding update. Child closure indicates acceptance into the parent. Release or arrival on the default branch follows the rest of the branch stack.

## Parent integration

The parent owner accepts child changes progressively in dependency order. Each child targets the parent branch. After each batch of related changes, reconcile contracts, code, tests and documentation and verify the combined state. The parent branch is the base for subsequent work. Once the required child work and parent criteria are satisfied, submit the parent change request to its own receiving branch and repeat review, verification and acceptance at that level.

Use an integration implementation Task for independently tracked repository changes such as composition, conflict remediation after a merge or shared documentation reconciliation. Branch from the parent after the necessary prerequisites are merged, and submit the Task change to that parent. Resolve routine merge conflicts on the relevant child branch before acceptance, so that accepting the parent does not require an extra issue or branch.

## When work changes

| Event | Action |
| --- | --- |
| Receiving branch advances | Reassess the diff and the candidate merge state against the new base. Update the child branch only as needed under repository policy. Refresh affected evidence before acceptance. |
| Shared interface changes | Record the contract change and its compatibility or migration plan. Notify affected work through the tracker. Resolve blockers, update affected branches and rerun contract and integration checks. |
| Requirements change during delivery | Update the proposal or issue and trace the changed requirement to affected work, docs and tests. Rescope the work and reassess prior evidence before merging. |
| Parent integration fails | Record the failing parent revision, expected outcome and reproduction evidence. Route unmerged defects back to the author. For changes needed in the combined state, open a remediation Task based on the parent, or revert through the same reviewable lifecycle when necessary. Repeat affected checks after the correction is merged. |
| A child is reverted or invalidated | Reopen or replace its issue with links to the original acceptance and the invalidating change. Reassess dependent work and parent acceptance against the new state. |
| Examined revision or relevant criteria change | Apply the [evidence validity rules](verification.md#evidence-validity) before relying on past findings. |

## Evidence-only work

Use an issue for independently tracked verification or review that produces findings without changing the repository. Attach evidence to the issue or link an existing review or check and identify the examined revision. The responsible owner accepts the evidence against the issue criteria and records closure. A detached or disposable checkout can isolate test execution. Submit a change request when the work produces repository changes.
