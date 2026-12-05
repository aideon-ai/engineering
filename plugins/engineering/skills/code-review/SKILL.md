---
name: code-review
description: Independently review a change request or proposed diff for correctness, repository standards, and compliance with its issue and architectural contracts.
---

# Code review

1. Use the configured Git workflow to resolve the [change request](../../templates/delivery/change-request.md) or proposed diff to its head and declared receiving branch. Identify the examined receiving revision. Read the linked [work item](../../templates/work/work-item.md), relevant parent outcomes, changed contracts and applicable repository standards. Use tracker guidance as needed. State which inputs are missing if they limit the review.
2. Inspect the complete proposed diff on two axes. For standards, check repository conventions, domain constraints and compatibility. For intent, check correctness against the issue, parent outcome and contracts, including regressions and changes beyond scope. Run focused checks when they can resolve a material concern. Apply the [verification reference](../../references/verification.md) to evidence and revision validity.
3. Record [review findings](../../templates/delivery/review-and-verification.md#review-findings) with severity, location, impact and supporting observation. State the examined revisions, any material checks or limitations, and whether you found a blocker. Leave the examined change unmodified and route remediation to the author. Use [verify](../verify/SKILL.md) when a criterion needs a behavioural verdict.
