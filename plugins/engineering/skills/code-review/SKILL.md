---
name: code-review
description: Independently review a PR or proposed diff for correctness, repository standards, and compliance with its issue and architectural contracts.
---

# Code review

1. Resolve the PR or proposed diff to its head and declared receiving branch. Identify the examined receiving revision. Read the issue, relevant parent outcomes, changed contracts and applicable repository standards. State which inputs are missing if they limit the review.
2. Inspect the complete proposed diff on two axes. For standards, check repository conventions, domain constraints and compatibility. For intent, check correctness against the issue, parent outcome and contracts, including regressions and changes beyond scope. Run focused checks when they can resolve a material concern. Apply the [verification reference](../../references/verification.md) to evidence and revision validity.
3. Return actionable findings with severity, location, impact and supporting observation. State the examined revisions, any material checks or limitations, and whether you found a blocker. Leave the examined change unmodified and route remediation to the author. Use [verify](../verify/SKILL.md) when a criterion needs a behavioural verdict.
