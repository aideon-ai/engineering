# Engineering product specification

## Purpose

Make substantial software changes independently actionable and collectively verifiable. A planning session should leave a durable handoff a fresh session can implement with a smaller area of the codebase in context. The user chooses the models and execution environment.

The unit of architectural reasoning is the [domain](methodology/domain-model.md). The unit of delivery tracking is the [work item](methodology/work-model.md). The unit of execution for repository changes is the branch and its [receiving branch](methodology/git-lifecycle.md). Domains persist across work items. Delivery and branch structure vary with the change.

Engineering consists of seven specialist plugins of self-contained Markdown skills, with a Claude Code bundle that installs all seven. Each skill describes an activity and contains the rules and templates it uses. The [methodology documents](methodology/) define the common rules for the method as a whole. [Repository configuration](methodology/principles.md#discover-repository-configuration) connects these activities to Git, change review, work tracking and project checks. The tracker and review provider are configured independently.

## Workflow

| Situation | Work and handoff |
| --- | --- |
| Incoming request | Identify the outcome and first uncertainty. Clarify in an interview or persist a decision map when decisions span sessions. Link research and experiments to the question they inform. |
| Proposed change needs design | Establish a [proposed specification](methodology/documentation-model.md) against a known revision. Design affected domains and contracts where needed. |
| Work needs decomposition | Create only the levels that clarify the outcome or make implementation independently actionable. Capture dependencies and evidence requirements in the issues. |
| Several issues can advance | Reconstruct dependencies and ownership from the configured tracker, review surface and Git. Coordinate independent implementation and assurance as work becomes ready. |
| An issue is actionable | Implement and test in an isolated worktree. Submit a change request to the declared receiving branch. Evidence-only issues use an evidence handoff. |
| A change request is ready | Review the implementation and verify the outcome against the applicable issues and contracts. Record findings and the revision examined. |
| A change request has current review and verification evidence | The receiving owner uses [integrate](../plugins/engineering-assurance/skills/integrate/SKILL.md#accept-a-change-request) to accept a standalone, child or parent change request and confirm the issue disposition. |
| Child changes are ready | Accept and merge into the parent as they become ready, then verify the combined outcome. Submit the parent change request to its own receiving branch for the next round of review and acceptance. |
| Workstream ends or recurring friction emerges | Review delivery evidence and propose the smallest useful improvement. |

A small defect can start with one Task and a regression check. A cross-domain change can start with a contract, then proceed as concurrent domain Tasks and progressively integrated parent acceptance. Current documentation travels with the affected change and becomes authoritative on the receiving branch after acceptance and merge.

Apply [quality considerations](methodology/principles.md#establish-quality-throughout-delivery) throughout the activities needed for a change.

## Skill entry points

| Activity | Skills |
| --- | --- |
| Guidance and adoption | [Engineering guide](../plugins/engineering-core/skills/engineering-guide/SKILL.md), [setup](../plugins/engineering-core/skills/setup-engineering/SKILL.md), [intake](../plugins/engineering-core/skills/intake/SKILL.md), [triage](../plugins/engineering-core/skills/triage/SKILL.md) |
| Exploration and clarification | [Grilling](../plugins/engineering-discovery/skills/grilling/SKILL.md), [grill me](../plugins/engineering-discovery/skills/grill-me/SKILL.md), [grill with docs](../plugins/engineering-discovery/skills/grill-with-docs/SKILL.md), [Wayfinder](../plugins/engineering-discovery/skills/wayfinder/SKILL.md), [research](../plugins/engineering-discovery/skills/research/SKILL.md), [prototype](../plugins/engineering-discovery/skills/prototype/SKILL.md), [diagnosing bugs](../plugins/engineering-discovery/skills/diagnosing-bugs/SKILL.md), [questionnaire](../plugins/engineering-discovery/skills/to-questionnaire/SKILL.md) |
| Requirements and architecture | [Specify](../plugins/engineering-design/skills/specify/SKILL.md), [design domains](../plugins/engineering-design/skills/design-domains/SKILL.md), [improve codebase architecture](../plugins/engineering-design/skills/improve-codebase-architecture/SKILL.md) |
| Delivery planning | [Plan epics](../plugins/engineering-planning/skills/plan-epics/SKILL.md), [plan features](../plugins/engineering-planning/skills/plan-features/SKILL.md), [define stories](../plugins/engineering-planning/skills/define-stories/SKILL.md), [plan tasks](../plugins/engineering-planning/skills/plan-tasks/SKILL.md) |
| Execution | [Manage workstream](../plugins/engineering-delivery/skills/manage-workstream/SKILL.md), [implement](../plugins/engineering-delivery/skills/implement/SKILL.md), [TDD](../plugins/engineering-delivery/skills/tdd/SKILL.md) |
| Assurance and integration | [Code review](../plugins/engineering-assurance/skills/code-review/SKILL.md), [verify](../plugins/engineering-assurance/skills/verify/SKILL.md), [integrate](../plugins/engineering-assurance/skills/integrate/SKILL.md) |
| Knowledge and improvement | [Handoff](../plugins/engineering-improvement/skills/handoff/SKILL.md), [writing for agents](../plugins/engineering-improvement/skills/writing-for-agents/SKILL.md), [retro](../plugins/engineering-improvement/skills/retro/SKILL.md) |

Use a [questionnaire](../plugins/engineering-discovery/skills/to-questionnaire/SKILL.md) for a stakeholder who needs to respond outside the engineering session. Pass linked answers to the relevant decision issue or proposal. See the [Engineering guide](../plugins/engineering-core/skills/engineering-guide/SKILL.md) for choosing workflows and session boundaries.

## Release acceptance

Each skill can start from its stated inputs without the originating session. A skill installed alone resolves its references, templates and setup seeds from an unrelated product checkout, with AI Hero and the other plugins absent. The [evaluation guide](../tests/engineering/README.md) defines the installation checks, lifecycle fixtures and session scenarios.
