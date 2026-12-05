---
name: verify
description: Independently verify a work item, proposed merge, or integrated state against requirements and acceptance criteria.
---

# Verify

1. Read the [work item](../../templates/work/work-item.md), linked requirements and definition of done. Use the repository’s verification guidance and consult the Git workflow when examining a change request. Identify applicable parent or contract criteria. Pin the revision and, for a change request, the receiving revision and relevant candidate merge state. List the criteria you can assess from the available inputs.
2. Use the [verification reference](../../references/verification.md) to choose scope, check existing evidence and exercise the gaps. Observe behaviour or run relevant product checks in an isolated environment where needed. Include applicable contract, quality and operational criteria. Use the [security evidence guidance](../../support/design-domains/SECURITY.md) for changes to a trust boundary, permission decision, sensitive-data flow or security control. Use the [operational evidence guidance](../../support/design-domains/OPERATIONS.md) for material operational effects. Cover each criterion and distinguish observed results from assumptions. Report missing operational decisions as open, with their owner.
3. Record [verification evidence](../../templates/delivery/review-and-verification.md#verification-evidence) with the revisions, relevant environment, evidence and verdict for each criterion, and actionable reproduction details for failures. Mark missing or stale evidence explicitly. Leave the examined work unmodified and route required changes to the author or parent integrator. For tracked evidence-only work, use the [Git lifecycle](../../references/git-lifecycle.md#evidence-only-work) to hand off the evidence for acceptance.
