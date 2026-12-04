# Engineering product specification

## Purpose

Make substantial software changes independently actionable and collectively verifiable. A planning session should leave a durable handoff a fresh session can implement with a smaller area of the codebase in context. The user chooses the models and execution environment.

The unit of architectural reasoning is the [domain](references/domain-model.md). The unit of delivery tracking is the [work item](references/work-model.md). The unit of execution for repository changes is the branch and its [receiving branch](references/git-lifecycle.md). Domains persist across work items. Delivery and branch structure vary with the change.

The first release consists of Markdown skills and references packaged as one independently installable plugin. Git, GitHub and existing product tools supply execution and tracking. The package has no runtime service, model selection, scheduler or agent orchestration.

## Workflow

| Situation | Work and handoff |
| --- | --- |
| Incoming request | Identify the desired outcome, likely scope and missing information. Route to the activity that can advance the work. |
| Proposed change needs design | Establish a [proposed specification](references/documentation-model.md) against a known revision. Design affected domains and contracts where needed. |
| Work needs decomposition | Create only the levels that clarify the outcome or make implementation independently actionable. Capture dependencies and evidence requirements in the issues. |
| An issue is actionable | Implement and test in an isolated worktree. Submit a PR to the declared receiving branch. Evidence-only issues use an evidence handoff. |
| A PR is ready | Review the implementation and verify the outcome against the applicable issues and contracts. Record findings and the revision examined. |
| A PR has current review and verification evidence | The receiving owner uses [integrate](skills/integrate/SKILL.md#accept-a-pr) to accept a standalone, child or parent PR and confirm the issue disposition. |
| Child changes are ready | Accept and merge into the parent as they become ready, then verify the combined outcome. Submit the parent PR to its own receiving branch for the next round of review and acceptance. |

A small defect can start with one Task and a regression check. A cross-domain change can start with a contract, then proceed as concurrent domain Tasks and progressively integrated parent acceptance. Current documentation travels with the affected change and becomes authoritative on the receiving branch after acceptance and merge.

## Skill entry points

| Skill | Use it to produce |
| --- | --- |
| [intake](skills/intake/SKILL.md) | A classification and next activity from a request, issue or source artefact. |
| [specify](skills/specify/SKILL.md) | A persistent proposed specification another session can plan from. |
| [plan-epics](skills/plan-epics/SKILL.md) | Verifiable delivery outcomes and their dependencies. |
| [plan-features](skills/plan-features/SKILL.md) | Capability increments grounded in affected domains. |
| [define-stories](skills/define-stories/SKILL.md) | Coherent additions, amendments and retirements of requirements. |
| [plan-tasks](skills/plan-tasks/SKILL.md) | Independently actionable implementation, integration or verification issues. |
| [design-domains](skills/design-domains/SKILL.md) | Domain boundaries, contracts and associated current documentation changes. |
| [implement](skills/implement/SKILL.md) | A PR with developer evidence, or a findings handoff for evidence-only work. |
| [code-review](skills/code-review/SKILL.md) | Independent findings on repository standards, change intent and architectural constraints. |
| [verify](skills/verify/SKILL.md) | Independent evidence and a verdict against stated outcomes. |
| [integrate](skills/integrate/SKILL.md) | Acceptance of a standalone or stacked PR, a verified parent outcome, or actionable remediation. |

## Release acceptance

Each skill can start from its stated inputs without the originating session. The installed package resolves the six references from an unrelated product checkout with AI Hero absent. The [evaluation guide](https://github.com/fenrick/claude-skills/tree/main/tests/engineering) defines the packaging checks, lifecycle fixtures and session scenarios.
