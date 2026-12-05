---
name: plan-tasks
description: Plan independently actionable domain changes, integration changes, or verification Tasks.
---

# Plan tasks

1. Read the proposed work or parent record using the tracker guidance. Use domain and verification guidance to locate the relevant records and runnable checks. Read the work scope, parent criteria and domain contracts. Inspect the affected code, checks and overlapping active work. Sketch the likely change and smallest runnable check for each candidate. Use the project's actual commands and identify their prerequisites. Where consequences, concurrency or a contract make the seam unclear, use [test design](../tdd/TEST-DESIGN.md#choose-a-seam). If the check needs work beyond the boundary, add a prerequisite, investigate feasibility or revise the split.
2. Apply the [decomposition and shared-resource checks](../../references/work-model.md#decomposition). Trace each concurrent Task’s likely edits and writes, including generated output. Resolve contract and resource ownership before work begins, with blockers and merge order where needed. When work needs behaviour-preserving prerequisites or moves supported consumers across an incompatible change, use [staged changes](../../references/work-model.md#staged-changes). Use [design-domains](../design-domains/SKILL.md) to settle shared contracts and the [Git lifecycle](../../references/git-lifecycle.md#parent-integration) to identify separate integration work.
3. Record [Tasks](../../templates/work/work-item.md#task) or return drafts with scope, links, dependencies, expected evidence and receiving branch or a parent reference that determines it. Confirm each Task can start from its recorded inputs and the parent outcome has a verification point. For substantial or parallel work, walk the trace from requirements to work and evidence, then from work back to its governing outcome. Changes to code, tests or docs use a change request. A Task that only runs checks hands off findings.
