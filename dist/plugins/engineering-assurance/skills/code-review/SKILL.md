---
name: code-review
description: Independently review a change request or proposed diff for correctness, repository standards, and compliance with its issue and architectural contracts.
---

# Code review

1. Pin the head and examined receiving revision using the configured Git workflow and [change request](../../templates/delivery/change-request.md). Inspect the commit list and obtain the complete diff for the requested comparison.

   - **Proposed change:** Use `git diff "$receiving_sha...$candidate_sha"` or the equivalent configured provider diff. A named receiving ref selects the receiving revision for this merge-base comparison.
   - **Explicit tree comparison:** Use `git diff "$receiving_sha" "$candidate_sha"` when asked for differences between those two repository states.
   - **Integration verification:** Use [verify](../verify/SKILL.md) to check the prospective combined state against the pinned receiving revision.

   For a working-copy review, also inspect staged, unstaged and relevant untracked files and identify the snapshot. An empty diff has no changes to review. An unavailable or partial diff leaves the affected review incomplete.
2. Find the intent in the linked [work item](../../templates/work/work-item.md), proposal, relevant parent outcome and contracts. Follow commit references or ask for the source if needed. Find applicable repository and path-scoped agent guidance, coding standards and contribution rules. Apply the [review techniques](REVIEW-TECHNIQUES.md) in two separate passes. Examine standards and design, including test quality. Then examine missing, incorrect and out-of-scope behaviour against the stated intent. For changes to a trust boundary, permission decision, sensitive-data flow or security control, apply the [security guidance](../../support/design-domains/SECURITY.md) to review the design and intent. Continue the standards pass if missing intent limits the other pass. Use separate contexts for substantial reviews where authorised and useful.
3. Record a separate disposition for each pass using the [findings structure](../../templates/delivery/review-and-verification.md#review-findings). Cite evidence and the requested correction for each material finding. Use focused checks to resolve a concern and state their scope. Leave the examined change unmodified and route corrections to the author. Use [verify](../verify/SKILL.md) for criterion-level evidence and [revision validity](../../references/verification.md#evidence-validity) for check applicability.
