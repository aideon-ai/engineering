---
name: integrate
description: Accept a reviewed change request into its receiving branch, or integrate child changes and prepare a verified parent change request.
---

# Integrate

Read the tracker, Git workflow and verification guidance for the work under acceptance.

## Accept a change request

If the request is already merged and the work item is still open, use the [Git lifecycle](../../references/git-lifecycle.md#submit-accept-and-close) to recover the acceptance and complete the tracker update.

1. Start with the [change request](../../templates/delivery/change-request.md), work item, declared receiving branch and acceptance criteria. Confirm receiving-owner authority. Inspect the current diff and check that the [review and verification records](../../templates/delivery/review-and-verification.md) apply to the head and receiving state under the [evidence validity rules](../../references/verification.md#evidence-validity). Obtain missing assessment through [code-review](../code-review/SKILL.md) or [verify](../verify/SKILL.md).
2. Return any blocker to the author or parent owner with the affected criterion and revision. If scope, findings, evidence and repository checks support acceptance, merge and record closure using the [Git lifecycle](../../references/git-lifecycle.md#submit-accept-and-close). This applies to standalone, child and parent change requests.

## Integrate a parent

1. Read the parent issue, dependencies and required child work. Identify the parent branch and its receiving branch. Accept eligible child change requests in dependency order using the steps above, then verify the combined state against the parent criteria.
2. Reconcile interfaces, code, tests and documents. When combined verification fails, record the failing revision and reproduction. Use the [failure rules](../../references/git-lifecycle.md#when-work-changes) to return unmerged work to its author or track a remediation Task on the parent. Repeat affected checks.
3. When required child work is accepted and parent criteria have current evidence, submit the parent change request to its receiving branch with links to children and evidence. Hand off for review and acceptance at that level. Record the [integration outcome](../../templates/delivery/handoff-and-integration.md#integration-outcome) at meaningful consolidation points and before a handoff.
