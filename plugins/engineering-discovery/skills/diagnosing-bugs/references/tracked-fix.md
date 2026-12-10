# Tracked fix

Use this when an authorised fix belongs to tracked work and the `implement` skill in Engineering Delivery (`engineering-delivery`) is unavailable. Otherwise hand that skill the defect record, minimised repro, confirmed hypothesis with its supporting observation, regression seam and receiving branch.

## Establish execution

A repository-changing work item has an isolated worktree on its own branch, named in its **Branch** field. Create that branch from the branch in its **Receiving branch** field. Use both names as written. Do not work out a branch from a naming rule or another issue. The item is blocked until its receiving branch exists on the remote. The parent owner creates it. Confirm the receiving branch before creating or retargeting a change request.

Read current Git refs before choosing a base. Fetch from the authoritative remote where one is configured. Reuse a work item's existing branch and worktree when resuming, after checking for pending changes and other active authors. Remove a worktree or branch only after checking for unpublished work, dependencies on the ref and required historical records.

## Submit

Use the configured Git workflow to make the change available and request review. A change request can be a hosted review or a durable record with a reachable branch or reviewable patch, the head revision, receiving branch and examined base.

The author verifies the scoped change, reconciles code, tests and documentation, makes the branch available and submits the change request with the work item, head revision, receiving branch, what changed and why with important scope limits, and developer evidence such as the regression test before and after the fix. Include open checks and merge risks when they apply. The author hands off at submission and resumes if remediation is requested. Refresh the change description, scope and evidence when the candidate changes. The receiving owner accepts and merges, and the author does not close the work item.
