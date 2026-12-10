# Git lifecycle rules for the Git workflow

Use these rules when drafting or revising the repository's Git workflow.

## Receiving branches and worktrees

At every level, each work item that changes the repository has its own branch for the work that meets it. It also has an isolated worktree. The planner records the exact name in the item's **Branch** field, using repository naming conventions or a unique name such as `work/123-short-description`. The item's **Receiving branch** field holds its parent's exact **Branch**. Root work receives into the project default unless another destination is agreed. Agents use these fields as written and do not work out a branch from a naming rule or another issue. The parent owner creates a parent's branch from its receiving branch before any child starts. Until it exists, the children are blocked. Confirm the receiving branch before creating or retargeting a change request.

Read current Git refs before choosing a base. Fetch from the authoritative remote where one is configured. Reuse a work item's existing branch and worktree when resuming, after checking for pending changes and other active authors. Keep worktrees and branches short-lived through progressive integration.

## Merge confirmation

Merge into the declared receiving branch using the allowed strategy and retention policy. Confirm the actual merge and definition of done before updating the work item's disposition. Use explicit closure when review and tracking are separate or native closure does not correspond to the receiving branch and acceptance. Link the merge and acceptance decision from the work item where the native record does not establish both. Child closure indicates acceptance into the parent. Release or arrival on the default branch follows the rest of the branch stack.

A durable Markdown record can supply the acceptance decision and evidence when the review surface has no native acceptance facility.

## Recovery

If the tracker update fails after a merge, recover the intended disposition. Use the review record and Git to confirm the accepted result on the declared receiving branch. For squash or rebase, use the recorded landed revision when the original head is no longer an ancestor. Check the current tracker state and complete only the outstanding update.

## History retention

Remove worktrees and branches only after checking for unpublished work, dependencies on the ref and required historical records. Historical documents, such as superseded ADRs, are retrieved from the last retained revision that contains them. If a squash or rebase would leave that revision outside retained history, preserve the exact revision in an agreed durable ref before removing the temporary branch. Verify reachability and file retrieval from a fresh fetch after integration and cleanup.
