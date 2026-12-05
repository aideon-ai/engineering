---
name: engineering-guide
description: Choose an Engineering workflow and decide which activities need separate sessions.
disable-model-invocation: true
---

# Engineering guide

Start with the user's situation and identify what is already settled, what prevents progress and what the next person or session will need. Read the proposed skill’s instructions if it is installed. Use the route below to recommend an activity when its skill is unavailable. Give a short route with the first action and its input, then stop. Choose only activities that change the outcome.

| Situation | Example route |
| --- | --- |
| Unclear idea that fits one conversation | [Grill with docs](../grill-with-docs/SKILL.md) when grounded in a codebase. Use [grill-me](../grill-me/SKILL.md) for an idea independent of a repository. Hand agreed decisions to [specify](../specify/SKILL.md) if they need a durable proposal. |
| Important decisions span sessions | [Wayfinder](../wayfinder/SKILL.md) → [specify](../specify/SKILL.md). Resolve facts with [research](../research/SKILL.md), uncertainties that need an experiment with [prototype](../prototype/SKILL.md), and questions for an external stakeholder with [to-questionnaire](../to-questionnaire/SKILL.md). |
| Raw request or issue backlog | [Intake](../intake/SKILL.md) gets one input to its next activity. [Triage](../triage/SKILL.md) assesses and records tracked requests' readiness and disposition. |
| Clear, small enhancement | [Define stories](../define-stories/SKILL.md) if requirements change, or [plan tasks](../plan-tasks/SKILL.md) if a bounded issue is needed. Go directly to [implement](../implement/SKILL.md) when an issue is already actionable. |
| Substantial new capability | [Specify](../specify/SKILL.md) → [plan epics](../plan-epics/SKILL.md) or [plan features](../plan-features/SKILL.md) as warranted. Use [design domains](../design-domains/SKILL.md) where responsibilities or interfaces need settling, then [plan tasks](../plan-tasks/SKILL.md). |
| Unknown defect | [Diagnosing bugs](../diagnosing-bugs/SKILL.md) establishes a failing loop and cause. Use [TDD](../tdd/SKILL.md) for the regression and [implement](../implement/SKILL.md) for tracked delivery. |
| Architecture causing recurring friction | [Improve codebase architecture](../improve-codebase-architecture/SKILL.md) finds candidates. [Design domains](../design-domains/SKILL.md) develops the selected boundary or interface. Track and plan only the agreed change. |
| Concurrent work with dependencies | [Plan tasks](../plan-tasks/SKILL.md) → [manage workstream](../manage-workstream/SKILL.md) for coordination → [integrate](../integrate/SKILL.md) at the receiving level. |
| A proposed change needs acceptance | [Code review](../code-review/SKILL.md) assesses the diff. [Verify](../verify/SKILL.md) establishes evidence by criterion. [Integrate](../integrate/SKILL.md) accepts with current evidence and appropriate authority. |
| Completed or troubled workstream | [Retro](../retro/SKILL.md) identifies improvements from actual delivery evidence. Use [writing for agents](../writing-for-agents/SKILL.md) for changes to agent-facing guidance. |

Use [setup engineering](../setup-engineering/SKILL.md) when repository conventions need discovering or establishing. Follow the [repository configuration guidance](../../references/principles.md#discover-repository-configuration) for the next activity. Existing clear conventions are sufficient.

## Example in an existing application

For an API field migration, settle the old and new contract and the retirement evidence before planning consumer Tasks. Give each independent implementer the agreed contract, owned scope, receiving branch and check. Give the parent verifier the combined candidate and consumer inventory. Start removal once the retirement evidence covers the supported consumers.

## Session boundaries

Continue a tightly coupled conversation while its unresolved reasoning matters and the next activity fits. Persist decisions before handing work off. Use fresh sessions for independently actionable domain Tasks, independent assurance, and management resumption. Read [phase boundaries](PHASE-BOUNDARIES.md) when deciding whether to continue, start fresh, hand off, delegate or compact. The user chooses the tools and models.
