# Git lifecycle for a workstream

## Execution and branch bases

At every level, each work item that changes the repository has its own branch for the work that meets it. It also has an isolated worktree. The planner records the exact name in the item's **Branch** field, using repository naming conventions or a unique name such as `work/123-short-description`. The item's **Receiving branch** field holds its parent's exact **Branch**. Root work receives into the project default unless another destination is agreed. Agents use these fields as written and do not work out a branch from a naming rule or another issue. The parent owner creates a parent's branch from its receiving branch before any child starts. Until it exists, the children are blocked. Confirm the receiving branch before creating or retargeting a change request. Read current Git refs before choosing a base, fetching from the authoritative remote where one is configured. Integrate progressively so that worktrees and branches are short-lived.

## Submit, accept and close

1. The author verifies the scoped change and reconciles code, tests and documentation. Then the author submits a change request. The author hands off at submission and resumes if remediation is requested.
2. The receiving owner inspects the change and obtains independent review and verification, including verification of the candidate merge state where relevant, and records the acceptance decision.
3. The receiving owner merges into the declared receiving branch and confirms the actual merge and definition of done before updating the work item's disposition. Child closure indicates acceptance into the parent.
4. Link the merge and acceptance decision from the work item where the native record does not establish both. If the tracker update fails after a merge, recover the intended disposition and use the review record and Git to confirm the accepted result on the declared receiving branch. For squash or rebase, use the recorded landed revision when the original head is no longer an ancestor. Check the current tracker state and complete only the outstanding update.

Treat a dependency as satisfied only after confirming the merge and disposition.

## Parent integration

The parent owner accepts each child change into the parent's **Branch** in dependency order. Accepting a child checks the child's criteria and the repository's checks on the candidate merge. Record an unmet parent criterion as incomplete until every required child is accepted. Continue with ready work. When every required child is accepted, reconcile contracts, code, tests and documentation. Then verify the combined state against the parent's criteria, and submit the parent change request from the parent's **Branch** to its **Receiving branch** for review, verification and acceptance at that level. A parent is accepted only after each required child is accepted and the parent's own criteria are verified on the combined state.

Use an integration implementation Task for independently tracked repository changes such as composition, conflict remediation after a merge or shared documentation reconciliation. Branch it from the parent after the necessary prerequisites are merged, and submit it to that parent. Before acceptance, resolve routine merge conflicts on the relevant child branch. Parent acceptance by itself does not need an extra issue or branch.

## When work changes

| Event | Action |
| --- | --- |
| Receiving branch advances | Have the diff and candidate merge state reassessed against the new base. Update child branches only as needed under repository policy. Refresh affected evidence before acceptance. |
| Shared interface changes | Ensure the contract change and its compatibility or migration plan are recorded. Notify affected work through the tracker. Resolve blockers, update affected branches and rerun contract and integration checks. |
| Requirements change during delivery | Update the proposal or issue and trace the changed requirement to affected work, docs and tests. Rescope the work and reassess prior evidence before merging. |
| Parent integration fails | Record the failing parent revision, expected outcome and reproduction evidence. Route unmerged defects back to their authors. For changes needed in the combined state, open a remediation Task based on the parent, or revert through the same reviewable lifecycle when necessary. Repeat affected checks after the correction is merged. |
| A child is reverted or invalidated | Reopen or replace its issue with links to the original acceptance and the invalidating change. Reassess dependent work and parent acceptance against the new state. |
| Examined revision or relevant criteria change | Apply the [evidence validity rules](coordination.md#evidence-validity) before relying on past findings. |

## Evidence-only work

An evidence-only issue covers independently tracked verification or review that produces findings without changing the repository. The evidence is attached to the issue, or an existing review or check is linked, with the examined revision. The responsible owner accepts the evidence against the issue criteria and records closure. Work that produces repository changes needs a change request.
