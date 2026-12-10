---
name: code-review
description: Independently review a change request or proposed diff for correctness, repository standards, and compliance with its issue and architectural contracts.
license: MIT. See LICENSE.txt for the Engineering and AI Hero notices.
---

# Code review

1. Pin the head and examined receiving revision using the configured Git workflow and the [change request](references/review-inputs.md#change-request). Inspect the commit list and obtain the complete diff for the requested comparison.

   - **Proposed change:** Use `git diff "$receiving_sha...$candidate_sha"` or the equivalent configured provider diff. A named receiving ref selects the receiving revision for this merge-base comparison.
   - **Explicit tree comparison:** Use `git diff "$receiving_sha" "$candidate_sha"` when asked for differences between those two repository states.
   - **Integration verification:** Use the `verify` skill to check the prospective combined state against the pinned receiving revision. If that skill is unavailable, return the handoff for a separate session.

   For a working-copy review, also inspect staged, unstaged and relevant untracked files and identify the snapshot. An empty diff has no changes to review. An unavailable or partial diff leaves the affected review incomplete.
2. Find the intent in the linked [work item](references/review-inputs.md#work-item), proposal, relevant parent outcome and contracts. Follow commit references or ask for the source if needed. Find applicable repository and path-scoped agent guidance, coding standards and contribution rules. Apply the [review techniques](references/REVIEW-TECHNIQUES.md) in two separate passes. Examine standards and design, including test quality. Then examine missing, incorrect and out-of-scope behaviour against the stated intent. Report a change that settles an open design decision, or depends on one, as a blocking finding. Also report as blocking a change request that does not come from the work item's **Branch** or does not target its **Receiving branch**, or a **Receiving branch** that is not the parent's **Branch**. For changes to a trust boundary, permission decision, sensitive-data flow or security control, apply the [security guidance](references/security-review.md) to review the design and intent. Continue the standards pass if missing intent limits the other pass. Use separate contexts for substantial reviews where authorised and useful.
3. Record a separate disposition for each pass using the [findings structure](assets/review-and-verification.md#review-findings). Cite evidence and the requested correction for each material finding. Use focused checks to resolve a concern and state their scope. Leave the examined change unmodified and route corrections to the author. Use the `verify` skill for criterion-level evidence. Give it the work item, criteria and examined revisions. If that skill is unavailable, return the handoff for a separate session. Use [revision validity](references/revision-validity.md) for check applicability.
