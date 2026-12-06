---
name: engineering-guide
description: Choose an Engineering workflow and decide which activities need separate sessions.
disable-model-invocation: true
license: MIT. See LICENSE.txt for the Engineering and AI Hero notices.
---

# Engineering guide

Start with the user's situation and identify what is already settled, what prevents progress and what the next person or session will need. Read the proposed skill’s instructions if it is installed. Use the route below to recommend an activity when its skill is unavailable. Give a short route with the first action and its input, then stop. Choose only activities that change the outcome.

| Situation | Example route |
| --- | --- |
| Unclear idea that fits one conversation | `grill-with-docs` when grounded in a codebase. Use `grill-me` for an idea independent of a repository. Hand agreed decisions to `specify` if they need a durable proposal. |
| Important decisions span sessions | `wayfinder` → `specify`. Resolve facts with `research`, uncertainties that need an experiment with `prototype`, and questions for an external stakeholder with `to-questionnaire`. |
| Raw request or issue backlog | `intake` gets one input to its next activity. `triage` assesses and records tracked requests' readiness and disposition. |
| Clear, small enhancement | `define-stories` if requirements change, or `plan-tasks` if a bounded issue is needed. Go directly to `implement` when an issue is already actionable. |
| Substantial new capability | `specify` → `plan-epics` or `plan-features` as warranted. Use `design-domains` where responsibilities or interfaces need settling, then `plan-tasks`. |
| Unknown defect | `diagnosing-bugs` establishes a failing loop and cause. Use `tdd` for the regression and `implement` for tracked delivery. |
| Architecture causing recurring friction | `improve-codebase-architecture` finds candidates. `design-domains` develops the selected boundary or interface. Track and plan only the agreed change. |
| Concurrent work with dependencies | `plan-tasks` → `manage-workstream` for coordination → `integrate` at the receiving level. |
| A proposed change needs acceptance | `code-review` assesses the diff. `verify` establishes evidence by criterion. `integrate` accepts with current evidence and appropriate authority. |
| Completed or troubled workstream | `retro` identifies improvements from actual delivery evidence. Use `writing-for-agents` for changes to agent-facing guidance. |

Use `setup-engineering` when repository conventions need discovering or establishing. Before the next activity, start at the repository's agent entry point or existing project conventions and open only the guidance it needs: work tracker, triage roles, Git workflow, domain documentation or verification. Existing clear conventions are sufficient. Resolve only missing information that affects the current action.

## Where the skills are

Each skill belongs to one Engineering plugin. Recommend the skill by name and plugin. The handoff gives the intended outcome and a link to the work item, proposal, decision or evidence the skill needs, with any recorded dependencies or unresolved questions. Complete the current activity within its own scope. If the skill is unavailable, return the handoff for a separate session.

| Plugin | Skills |
| --- | --- |
| Engineering Core (`engineering-core`) | `engineering-guide`, `setup-engineering`, `intake`, `triage` |
| Engineering Discovery (`engineering-discovery`) | `grilling`, `grill-me`, `grill-with-docs`, `wayfinder`, `research`, `prototype`, `diagnosing-bugs`, `to-questionnaire` |
| Engineering Design (`engineering-design`) | `specify`, `design-domains`, `improve-codebase-architecture` |
| Engineering Planning (`engineering-planning`) | `plan-epics`, `plan-features`, `define-stories`, `plan-tasks` |
| Engineering Delivery (`engineering-delivery`) | `manage-workstream`, `implement`, `tdd` |
| Engineering Assurance (`engineering-assurance`) | `code-review`, `verify`, `integrate` |
| Engineering Improvement (`engineering-improvement`) | `handoff`, `writing-for-agents`, `retro` |

## Example in an existing application

For an API field migration, settle the old and new contract and the retirement evidence before planning consumer Tasks. Give each independent implementer the agreed contract, owned scope, receiving branch and check. Give the parent verifier the combined candidate and consumer inventory. Start removal once the retirement evidence covers the supported consumers.

## Session boundaries

Continue a tightly coupled conversation while its unresolved reasoning matters and the next activity fits. Persist decisions before handing work off. Use fresh sessions for independently actionable domain Tasks, independent assurance, and management resumption. Read [phase boundaries](references/PHASE-BOUNDARIES.md) when deciding whether to continue, start fresh, hand off, delegate or compact. The user chooses the tools and models.
