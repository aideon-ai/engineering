# Git lifecycle rules for the Git workflow

Use these rules when drafting or revising the repository's Git workflow.

## Receiving branches and worktrees

A repository-changing work item has an isolated worktree and an issue branch based on its declared receiving branch. Use the project default for root work unless another destination is agreed. For child work, use the parent branch. Establish a reachable parent branch before children need to branch from it. Use repository naming conventions, or a unique name such as `work/123-short-description`. Record the receiving branch with the work, and confirm it before creating or retargeting a change request.

Read current Git refs before choosing a base. Fetch from the authoritative remote where one is configured. Reuse a work item's existing branch and worktree when resuming, after checking for pending changes and other active authors. Keep worktrees and branches short-lived through progressive integration.

## Merge confirmation

Merge into the declared receiving branch using the allowed strategy and retention policy. Confirm the actual merge and definition of done before updating the work item's disposition. Use explicit closure when review and tracking are separate or native closure does not correspond to the receiving branch and acceptance. Link the merge and acceptance decision from the work item where the native record does not establish both. Child closure indicates acceptance into the parent. Release or arrival on the default branch follows the rest of the branch stack.

A durable Markdown record can supply the acceptance decision and evidence when the review surface has no native acceptance facility.

## Recovery

If the tracker update fails after a merge, recover the intended disposition. Use the review record and Git to confirm the accepted result on the declared receiving branch. For squash or rebase, use the recorded landed revision when the original head is no longer an ancestor. Check the current tracker state and complete only the outstanding update.

## History retention

Remove worktrees and branches only after checking for unpublished work, dependencies on the ref and required historical records. Historical documents, such as superseded ADRs, are retrieved from the last retained revision that contains them. If a squash or rebase would leave that revision outside retained history, preserve the exact revision in an agreed durable ref before removing the temporary branch. Verify reachability and file retrieval from a fresh fetch after integration and cleanup.
