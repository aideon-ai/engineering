---
name: engineering-guide
description: Choose an Engineering workflow and decide which activities need separate sessions.
disable-model-invocation: true
---

When a destination skill belongs to another package, hand off the work if that skill is unavailable. See [workflow transitions](../../references/principles.md#workflow-transitions).

# Engineering guide

Start with the user's situation and identify what is already settled, what prevents progress and what the next person or session will need. Read the proposed skill’s instructions if it is installed. Use the route below to recommend an activity when its skill is unavailable. Give a short route with the first action and its input, then stop. Choose only activities that change the outcome.

| Situation | Example route |
| --- | --- |
| Unclear idea that fits one conversation | `/engineering-discovery:grill-with-docs` when grounded in a codebase. Use `/engineering-discovery:grill-me` for an idea independent of a repository. Hand agreed decisions to `/engineering-design:specify` if they need a durable proposal. |
| Important decisions span sessions | `/engineering-discovery:wayfinder` → `/engineering-design:specify`. Resolve facts with `/engineering-discovery:research`, uncertainties that need an experiment with `/engineering-discovery:prototype`, and questions for an external stakeholder with `/engineering-discovery:to-questionnaire`. |
| Raw request or issue backlog | [Intake](../intake/SKILL.md) gets one input to its next activity. [Triage](../triage/SKILL.md) assesses and records tracked requests' readiness and disposition. |
| Clear, small enhancement | `/engineering-planning:define-stories` if requirements change, or `/engineering-planning:plan-tasks` if a bounded issue is needed. Go directly to `/engineering-delivery:implement` when an issue is already actionable. |
| Substantial new capability | `/engineering-design:specify` → `/engineering-planning:plan-epics` or `/engineering-planning:plan-features` as warranted. Use `/engineering-design:design-domains` where responsibilities or interfaces need settling, then `/engineering-planning:plan-tasks`. |
| Unknown defect | `/engineering-discovery:diagnosing-bugs` establishes a failing loop and cause. Use `/engineering-delivery:tdd` for the regression and `/engineering-delivery:implement` for tracked delivery. |
| Architecture causing recurring friction | `/engineering-design:improve-codebase-architecture` finds candidates. `/engineering-design:design-domains` develops the selected boundary or interface. Track and plan only the agreed change. |
| Concurrent work with dependencies | `/engineering-planning:plan-tasks` → `/engineering-delivery:manage-workstream` for coordination → `/engineering-assurance:integrate` at the receiving level. |
| A proposed change needs acceptance | `/engineering-assurance:code-review` assesses the diff. `/engineering-assurance:verify` establishes evidence by criterion. `/engineering-assurance:integrate` accepts with current evidence and appropriate authority. |
| Completed or troubled workstream | `/engineering-improvement:retro` identifies improvements from actual delivery evidence. Use `/engineering-improvement:writing-for-agents` for changes to agent-facing guidance. |

Use [setup engineering](../setup-engineering/SKILL.md) when repository conventions need discovering or establishing. Follow the [repository configuration guidance](../../references/principles.md#discover-repository-configuration) for the next activity. Existing clear conventions are sufficient.

## Example in an existing application

For an API field migration, settle the old and new contract and the retirement evidence before planning consumer Tasks. Give each independent implementer the agreed contract, owned scope, receiving branch and check. Give the parent verifier the combined candidate and consumer inventory. Start removal once the retirement evidence covers the supported consumers.

## Session boundaries

Continue a tightly coupled conversation while its unresolved reasoning matters and the next activity fits. Persist decisions before handing work off. Use fresh sessions for independently actionable domain Tasks, independent assurance, and management resumption. Read [phase boundaries](PHASE-BOUNDARIES.md) when deciding whether to continue, start fresh, hand off, delegate or compact. The user chooses the tools and models.
