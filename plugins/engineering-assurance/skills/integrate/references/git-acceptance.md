# Git acceptance

## Accept, merge and close

1. Confirm that the change request comes from the work item's **Branch** and targets its **Receiving branch**, and that the **Receiving branch** is the parent's **Branch**. Return a mismatch to the parent owner as a blocker. Use the configured Git workflow to inspect the change and obtain appropriate verification, including verification of the candidate merge state where relevant.
2. Record the acceptance decision and evidence in the configured review or work record. A durable Markdown record can supply this when the review surface has no native acceptance facility.
3. Merge into the declared receiving branch using the allowed strategy and retention policy. Confirm the actual merge and the definition of done before updating the work item's disposition. Use explicit closure when review and tracking are separate, or when native closure does not correspond to the receiving branch and acceptance.
4. Link the merge and the acceptance decision from the work item where the native record does not establish both. Child closure indicates acceptance into the parent. Release or arrival on the default branch follows the rest of the branch stack.

## Recover an interrupted acceptance

If the tracker update failed after a merge, recover the intended disposition. Use the review record and Git to confirm the accepted result on the declared receiving branch. For squash or rebase, use the recorded landed revision when the original head is no longer an ancestor. Check the current tracker state and complete only the outstanding update.

## Parent integration

The parent owner accepts each child change into the parent's **Branch** in dependency order. Accepting a child checks the child's criteria and the repository's checks on the candidate merge. Record an unmet parent criterion as incomplete until every required child is accepted. Continue with ready work. When every required child is accepted, reconcile contracts, code, tests and documentation. Then verify the combined state against the parent's criteria, and submit the parent change request from the parent's **Branch** to its **Receiving branch** for review, verification and acceptance at that level. A parent is accepted only after each required child is accepted and the parent's own criteria are verified on the combined state. As the author of the parent change request, hand off at submission and resume if remediation is requested. Refresh the change description, scope and evidence when the candidate changes.

Independently tracked repository changes in the parent, such as composition, conflict remediation after a merge or shared documentation reconciliation, belong in an integration implementation Task. That Task branches from the parent after the necessary prerequisites are merged and submits its change to the parent. Resolve routine merge conflicts on the relevant child branch before acceptance. Accept the parent on its existing issue and branch.

## When work changes

| Event | Action |
| --- | --- |
| Receiving branch advances | Reassess the diff and the candidate merge state against the new base. Update the child branch only as needed under repository policy. Refresh affected evidence before acceptance. |
| Shared interface changes | Record the contract change and its compatibility or migration plan. Notify affected work through the tracker. Resolve blockers, update affected branches and rerun contract and integration checks. |
| Requirements change during delivery | Update the proposal or issue and trace the changed requirement to affected work, documents and tests. Rescope the work and reassess prior evidence before merging. |
| Parent integration fails | Record the failing parent revision, the expected outcome and the reproduction evidence. Route unmerged defects back to the author. For changes needed in the combined state, open a remediation Task based on the parent, or revert through the same reviewable lifecycle when necessary. Repeat affected checks after the correction is merged. |
| A child is reverted or invalidated | Reopen or replace its issue with links to the original acceptance and the invalidating change. Reassess dependent work and parent acceptance against the new state. |
| Examined revision or relevant criteria change | Apply the [evidence validity rules](acceptance-inputs.md#evidence-validity) before relying on past findings. |
