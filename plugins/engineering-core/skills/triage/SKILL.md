---
name: triage
description: Move issues and external change requests through a state machine of triage roles, categorise, verify, grill if needed, and write agent-ready briefs.
disable-model-invocation: true
license: MIT. See LICENSE.txt for the Engineering and AI Hero notices.
---

# Triage

Move issues on the project issue tracker through a small state machine of triage roles.

If this repo accepts external change requests as requests for triage (see the issue-tracker config), triage covers them too. Use the same roles and state transitions. Resolve work and review identifiers using their configured namespaces. Some providers can assign the same number to both.

Read the repository tracker and triage conventions. Read the Git workflow when assessing a change request. Prepare changes for review when publication is outside the authorised scope. Use the [agent brief](references/AGENT-BRIEF.md) for handoffs.

## Roles

There are two **category** roles.

- `bug`: something is broken
- `enhancement`: new feature or improvement

There are five **state** roles.

- `needs-triage`: maintainer needs to evaluate
- `needs-info`: waiting on reporter for more information
- `ready-for-agent`: fully specified, ready for independent implementation. An item that an open decision blocks is not ready for an agent, even when its own fields are complete.
- `ready-for-human`: needs human implementation
- `wontfix`: will not be actioned

For a change request, the same states read against the attached code: `ready-for-agent` means a brief is attached and an agent should take the next step on the diff. `ready-for-human` means the next action needs a human. Acceptance of a change request belongs to the `integrate` skill in Engineering Assurance (`engineering-assurance`). Hand it the change request, work item, receiving branch and acceptance criteria. If that skill is unavailable, return the handoff for a separate session.

Apply one disposition state. Record the category as its nature label from the work labels: `bug` is `nature:defect` and `enhancement` is `nature:enhancement`, unless the mapping says otherwise. Category is independent of the delivery level (Epic, Feature, Story or Task), which has its own level label. If state roles conflict, flag it and ask the maintainer before doing anything else.

These are canonical role names. The actual label strings used in the issue tracker may differ. The mapping should have been provided to you. If the mapping is missing, resolve the relevant readiness value before writing.

An unlabelled issue normally goes to `needs-triage` first. From there it moves to `needs-info`, `ready-for-agent`, `ready-for-human` or `wontfix`. `needs-info` returns to `needs-triage` once the reporter replies. The maintainer can override at any time. Flag transitions that look unusual and ask before proceeding.

## Invocation

The maintainer invokes this skill and describes the desired outcome. Use the request to select the next action.

- "Show me anything that needs my attention"
- "Let's look at the linked request" (work item or change request)
- "Move this item to ready-for-agent"
- "What's ready for agents to pick up?"

## Show what needs attention

Query the issue tracker and present three buckets, oldest first:

1. **Unlabelled**: never triaged.
2. **`needs-triage`**: evaluation in progress.
3. **`needs-info` with reporter activity since the last triage notes**: needs re-evaluation.

When change requests are in scope, include external change requests in these buckets and tag each line `[change request]` or `[issue]`. Discovery finds only *external* change requests (the tracker config defines who counts as external), so a collaborator's in-flight change request is not triage work. This filter is discovery-only. An explicitly named change request is always triaged regardless of author.

Show counts and a one-line summary per item. Let the maintainer pick.

## Triage a specific issue or change request

1. **Gather context.** Read the full issue or change request (body, comments, labels, author, dates; for a change request, the diff too). Parse any prior triage notes so you don't re-ask resolved questions. Find the applicable domain glossary and ADRs. Start with the issue's links and the repository's guidance or documentation map. Find the glossary, requirements, public contracts and ADRs applicable to the affected domain at the relevant revision. Check domain-local records and follow links to shared or neighbouring records where the request crosses a boundary. Where a record is missing, inspect the code and tests for observed behaviour and flag any uncertainty about the intended behaviour. Run two checks against the codebase: (a) **redundancy**: search for an existing implementation of the requested behavior by domain concept (not just the request's wording), and report where you looked. Check for duplicate open issues and link the canonical request. (b) **prior disposition**: search closed issues and relevant decisions by behaviour and domain terms. Surface matching decisions and any changed conditions.

2. **Recommend.** Tell the maintainer your category and state recommendation with reasoning, plus a brief codebase summary relevant to the request (including whether it's already implemented). Wait for direction.

3. **Verify the claim.** Before any grilling, check that the claim is true. For a bug, reproduce it from the reporter's steps. For a change request, inspect the diff and verify the claimed behaviour against its declared base using an isolated checkout where execution is appropriate. Report what happened: confirmed (with code path), failed, or insufficient detail (a strong `needs-info` signal). A confirmed verification makes a much stronger agent brief.

4. **Grill (if needed).** If the request needs fleshing out, use the `grill-with-docs` skill in Engineering Discovery (`engineering-discovery`) to clarify it one question at a time. Hand it the request, prior triage notes and the open questions. If that skill is unavailable, return the handoff for a separate session and keep the current state until the intent is agreed. Capture the agreed intent and proposed terminology in the issue or linked proposal.

5. **Apply the outcome:**
   - `ready-for-agent`: post an agent brief comment ([AGENT-BRIEF.md](references/AGENT-BRIEF.md)).
   - `ready-for-human`: same structure as an agent brief, but note why it can't be delegated (judgment calls, external access, design decisions, manual testing).
   - `needs-info`: post triage notes (template below).
   - `wontfix`: record the reason with evidence. Link a matching implementation, canonical issue or prior decision as applicable. Close the issue when authorised. A rejected request remains discoverable through the tracker.
   - `needs-triage`: apply the role. Optional comment if there's partial progress.

## Quick state override

If the maintainer says "move #42 to ready-for-agent", trust them and apply the role directly. Confirm what you're about to do (role changes, comment, close), then act. Skip grilling. If moving to `ready-for-agent` without a grilling session, ask whether they want to write an agent brief.

## Needs-info template

```markdown
## Triage Notes

**What we've established so far:**

- point 1
- point 2

**What we still need from you (@reporter):**

- question 1
- question 2
```

Capture everything resolved during grilling under "established so far" so the work isn't lost. Ask specific questions that the reporter can answer. Do not ask for "more info".

## Resuming a previous session

If prior triage notes exist on the issue or change request, read them, check whether the reporter has answered any outstanding questions, and present an updated picture before continuing. Don't re-ask resolved questions.
