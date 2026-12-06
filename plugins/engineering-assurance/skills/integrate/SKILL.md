---
name: integrate
description: Accept a reviewed change request into its receiving branch, or integrate child changes and prepare a verified parent change request.
license: MIT. See LICENSE.txt for the Engineering and AI Hero notices.
---

# Integrate

Read the tracker, Git workflow and verification guidance for the work under acceptance.

## Accept a change request

If the request is already merged and the work item is still open, use the [recovery steps](references/git-acceptance.md#recover-an-interrupted-acceptance) to recover the acceptance and complete the tracker update.

1. Start with the [change request](references/acceptance-inputs.md#change-request), work item, declared receiving branch and acceptance criteria. Confirm receiving-owner authority. Inspect the current diff and check that the [review](references/acceptance-inputs.md#review-findings) and [verification](references/acceptance-inputs.md#verification-evidence) records apply to the head and receiving state under the [evidence validity rules](references/acceptance-inputs.md#evidence-validity). Obtain missing assessment through the `code-review` or `verify` skill. If the skill is unavailable, return the assessment request with the change request and revisions for a separate session.
2. Return any blocker to the author or parent owner with the affected criterion and revision. If scope, findings, evidence and repository checks support acceptance, merge and record closure using the [acceptance steps](references/git-acceptance.md#accept-merge-and-close). This applies to standalone, child and parent change requests.

## Integrate a parent

1. Read the parent issue, dependencies and required child work. Identify the parent branch and its receiving branch. Accept eligible child change requests in dependency order using the steps above, then verify the combined state against the parent criteria.
2. Reconcile interfaces, code, tests and documents. When combined verification fails, record the failing revision and reproduction. Use the [failure rules](references/git-acceptance.md#when-work-changes) to return unmerged work to its author or track a remediation Task on the parent. Repeat affected checks.
3. When required child work is accepted and parent criteria have current evidence, submit the parent change request to its receiving branch with links to children and evidence. Hand off for review and acceptance at that level. Record the [integration outcome](assets/handoff-and-integration.md#integration-outcome) at meaningful consolidation points and before a handoff.
