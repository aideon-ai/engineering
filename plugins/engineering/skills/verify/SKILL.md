---
name: verify
description: Independently verify a work item, proposed merge, or integrated state against requirements and acceptance criteria.
---

# Verify

1. Read the issue, linked requirements and definition of done. Identify applicable parent or contract criteria. Pin the revision and, for a PR, the receiving revision and relevant candidate merge state. List the criteria you can assess from the available inputs.
2. Use the [verification reference](../../references/verification.md) to choose scope, check existing evidence and exercise the gaps. Observe behaviour or run relevant product checks in an isolated environment where needed. Cover each criterion and distinguish observed results from assumptions.
3. Return the revisions and environment, evidence and verdict for each criterion, and actionable reproduction details for failures. Mark missing or stale evidence explicitly. Leave the examined work unmodified and route required changes to the author or parent integrator. For tracked evidence-only work, use the [Git lifecycle](../../references/git-lifecycle.md#evidence-only-work) to hand off the evidence for acceptance.
