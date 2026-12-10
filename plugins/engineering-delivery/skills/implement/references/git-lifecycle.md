# Git lifecycle for an author

## Establish execution

A repository-changing work item has an isolated worktree on its own branch, named in its **Branch** field. Create that branch from the branch in its **Receiving branch** field. Use both names as written. Do not work out a branch from a naming rule or another issue. The item is blocked until its receiving branch exists on the remote. The parent owner creates it. Confirm the receiving branch before creating or retargeting a change request.

Read current Git refs before choosing a base. Fetch from the authoritative remote where one is configured. When resuming, reuse the work item's existing branch and worktree after checking for pending changes and other active authors. Use worktrees and branches for a short time only. Leave their removal until unpublished work, dependencies on the ref and required [historical records](current-documentation.md#historical-records) have been checked.

## Submit

Use the configured Git workflow to make the change available and request review. A change request can be a hosted review or a durable record with a reachable branch or reviewable patch, the head revision, receiving branch and examined base.

Verify the scoped change and reconcile code, tests and documentation. Make the branch available and submit the [change request](../assets/change-request.md). Hand off at submission. The receiving owner obtains review and verification, records acceptance, merges into the receiving branch and confirms closure. Resume if remediation is requested. Refresh the change description, scope and evidence when the candidate changes.

## When work changes

| Event | Author action |
| --- | --- |
| Receiving branch advances | Reassess the diff and the candidate merge state against the new base. Update the branch only as needed under repository policy. Refresh affected evidence. |
| Shared interface changes | Route the contract change to its owner. Once the contract and its compatibility or migration plan are recorded, update the branch and rerun contract and integration checks. |
| Requirements change during delivery | Return the change to the proposal or issue owner. Resume against the rescoped work and reassess prior evidence. |
| Examined revision or relevant criteria change | Determine what the change invalidates before relying on earlier evidence. Rerun affected checks. |

Resolve routine merge conflicts on the child branch before acceptance.

## Evidence-only work

Use an issue for independently tracked verification or review that produces findings without changing the repository. Attach the evidence to the issue or link an existing review or check. Identify the examined revision. The responsible owner accepts the evidence against the issue criteria and records closure. A detached or disposable checkout can isolate test execution. Submit a change request when the work produces repository changes.
