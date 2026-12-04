# Git lifecycle

## Establish execution

A repository-changing work item has an isolated worktree and an issue branch based on its declared receiving branch. Use the project default for root work unless another destination is agreed. For child work, use the parent branch. Establish and publish a parent branch before children need to branch from it. Use repository naming conventions, or use a unique name such as `work/123-short-description`. Record the receiving branch with the work, and confirm it before creating or retargeting a PR.

Fetch current refs before choosing a base. Reuse a work item's existing branch and worktree when resuming, after checking for pending changes and other active authors. Keep worktrees and branches short-lived through progressive integration. Remove them only after checking for unpublished work, dependencies on the ref and required [historical records](documentation-model.md#architectural-decisions-and-history).

## Submit, accept and close

1. The author verifies the scoped change, reconciles code, tests and documentation, pushes the branch and submits a PR to the declared receiving branch. The PR links the issue and relevant parent or contract, and records the change, evidence and outstanding risks. The author hands off at submission and resumes if remediation is requested.
2. The receiving owner reviews the change and obtains appropriate [verification](verification.md), including verification of the candidate merge state where relevant. The owner confirms scope, findings, evidence and applicable repository checks before accepting the PR.
3. Merge to the declared receiving branch using the repository's allowed strategy, subject to the history requirements above. Confirm the actual merge and the issue's definition of done before closure. Use explicit GitHub issue closure for intermediate branches. GitHub's closing keywords can close linked issues on merging into the default branch. Use plain issue references where automatic closure would be premature.
4. Record acceptance and the merge link on the issue when GitHub's native record does not establish both. Child closure indicates acceptance into the parent. Release or arrival on the default branch follows the rest of the branch stack.

## Parent integration

The parent owner accepts child PRs progressively in dependency order. Each child targets the parent branch. After a meaningful batch, reconcile contracts, code, tests and documentation and verify the combined state. The parent branch is the base for subsequent work. Once the required child work and parent criteria are satisfied, submit the parent PR to its own receiving branch and repeat review, verification and acceptance at that level.

Use an integration implementation Task for independently tracked repository changes such as composition, conflict remediation after a merge or shared documentation reconciliation. Branch from the parent after the necessary prerequisites land, and submit the Task PR to that parent. Routine merge conflict resolution belongs on the relevant child branch before acceptance. Parent acceptance by itself requires no extra issue or branch.

## When work changes

| Event | Action |
| --- | --- |
| Receiving branch advances | Reassess the diff and the candidate merge state against the new base. Update the child branch only as needed under repository policy. Refresh affected evidence before acceptance. |
| Shared interface changes | Record the contract change and its compatibility or migration plan. Notify affected work through the tracker. Resolve blockers, update affected branches and rerun contract and integration checks. |
| Requirements change during delivery | Update the proposal or issue and trace the changed requirement to affected work, docs and tests. Rescope the work and reassess prior evidence before merging. |
| Parent integration fails | Record the failing parent revision, expected outcome and reproduction evidence. Route unmerged defects back to the author. For changes needed in the combined state, open a remediation Task based on the parent, or revert through the same reviewable lifecycle when necessary. Repeat affected checks after the correction lands. |
| A child is reverted or invalidated | Reopen or replace its issue with links to the original acceptance and the invalidating change. Reassess dependent work and parent acceptance against the new state. |
| Examined revision or relevant criteria change | Apply the [evidence validity rules](verification.md#evidence-validity) before relying on past findings. |

## Evidence-only work

Use an issue for independently tracked verification or review that produces findings without changing the repository. Attach evidence to the issue or link an existing PR review or check and identify the examined revision. The responsible owner accepts the evidence against the issue criteria and records closure. A detached or disposable checkout can isolate test execution. A PR is required when the work produces repository changes.
