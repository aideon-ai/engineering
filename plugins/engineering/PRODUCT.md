# Engineering product specification

## Purpose

Make substantial software changes independently actionable and collectively verifiable. A planning session should leave a durable handoff a fresh session can implement with a smaller area of the codebase in context. The user chooses the models and execution environment.

The unit of architectural reasoning is the [domain](references/domain-model.md). The unit of delivery tracking is the [work item](references/work-model.md). The unit of execution for repository changes is the branch and its [receiving branch](references/git-lifecycle.md). Domains persist across work items. Delivery and branch structure vary with the change.

Engineering ships as one independently installable Markdown plugin. Skills describe activities, references define common rules, and templates structure the information passed between sessions. [Repository configuration](references/principles.md#discover-repository-configuration) connects these activities to Git, change review, work tracking and project checks. The tracker and review provider are configured independently.

## Workflow

| Situation | Work and handoff |
| --- | --- |
| Incoming request | Identify the outcome and first uncertainty. Clarify in an interview or persist a decision map when decisions span sessions. Link research and experiments to the question they inform. |
| Proposed change needs design | Establish a [proposed specification](references/documentation-model.md) against a known revision. Design affected domains and contracts where needed. |
| Work needs decomposition | Create only the levels that clarify the outcome or make implementation independently actionable. Capture dependencies and evidence requirements in the issues. |
| Several issues can advance | Reconstruct dependencies and ownership from the configured tracker, review surface and Git. Coordinate independent implementation and assurance as work becomes ready. |
| An issue is actionable | Implement and test in an isolated worktree. Submit a change request to the declared receiving branch. Evidence-only issues use an evidence handoff. |
| A change request is ready | Review the implementation and verify the outcome against the applicable issues and contracts. Record findings and the revision examined. |
| A change request has current review and verification evidence | The receiving owner uses [integrate](skills/integrate/SKILL.md#accept-a-change-request) to accept a standalone, child or parent change request and confirm the issue disposition. |
| Child changes are ready | Accept and merge into the parent as they become ready, then verify the combined outcome. Submit the parent change request to its own receiving branch for the next round of review and acceptance. |
| Workstream ends or recurring friction emerges | Review delivery evidence and propose the smallest useful improvement. |

A small defect can start with one Task and a regression check. A cross-domain change can start with a contract, then proceed as concurrent domain Tasks and progressively integrated parent acceptance. Current documentation travels with the affected change and becomes authoritative on the receiving branch after acceptance and merge.

Apply [quality considerations](references/principles.md#establish-quality-throughout-delivery) throughout the activities needed for a change.

## Skill entry points

| Activity | Skills |
| --- | --- |
| Guidance and adoption | [Engineering guide](skills/engineering-guide/SKILL.md), [setup](skills/setup-engineering/SKILL.md), [intake](skills/intake/SKILL.md), [triage](skills/triage/SKILL.md) |
| Exploration and clarification | [Grilling](skills/grilling/SKILL.md), [grill me](skills/grill-me/SKILL.md), [grill with docs](skills/grill-with-docs/SKILL.md), [Wayfinder](skills/wayfinder/SKILL.md), [research](skills/research/SKILL.md), [prototype](skills/prototype/SKILL.md), [diagnosing bugs](skills/diagnosing-bugs/SKILL.md), [questionnaire](skills/to-questionnaire/SKILL.md) |
| Requirements and architecture | [Specify](skills/specify/SKILL.md), [design domains](skills/design-domains/SKILL.md), [improve codebase architecture](skills/improve-codebase-architecture/SKILL.md) |
| Delivery planning | [Plan epics](skills/plan-epics/SKILL.md), [plan features](skills/plan-features/SKILL.md), [define stories](skills/define-stories/SKILL.md), [plan tasks](skills/plan-tasks/SKILL.md) |
| Execution | [Manage workstream](skills/manage-workstream/SKILL.md), [implement](skills/implement/SKILL.md), [TDD](skills/tdd/SKILL.md) |
| Assurance and integration | [Code review](skills/code-review/SKILL.md), [verify](skills/verify/SKILL.md), [integrate](skills/integrate/SKILL.md) |
| Knowledge and improvement | [Handoff](skills/handoff/SKILL.md), [writing for agents](skills/writing-for-agents/SKILL.md), [retro](skills/retro/SKILL.md) |

Use a [questionnaire](skills/to-questionnaire/SKILL.md) for a stakeholder who needs to respond outside the engineering session. Pass linked answers to the relevant decision issue or proposal. See the [Engineering guide](skills/engineering-guide/SKILL.md) for choosing workflows and session boundaries.

## Release acceptance

Each skill can start from its stated inputs without the originating session. The installed package resolves the six references, templates and setup seeds from an unrelated product checkout with AI Hero absent. The [evaluation guide](https://github.com/fenrick/claude-skills/tree/main/tests/engineering) defines the packaging checks, lifecycle fixtures and session scenarios.
