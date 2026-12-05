---
name: triage
description: Move issues and external change requests through a state machine of triage roles, categorise, verify, grill if needed, and write agent-ready briefs.
disable-model-invocation: true
---

When a destination skill belongs to another package, hand off the work if that skill is unavailable. See [workflow transitions](../../references/principles.md#workflow-transitions).

# Triage

Move issues on the project issue tracker through a small state machine of triage roles.

If this repo treats external change requests as a request surface (see the issue-tracker config), triage covers them too. Use the same roles and state transitions. Resolve work and review identifiers using their configured namespaces. Some providers can assign the same number to both.

Read the repository tracker and triage conventions. Read the Git workflow when assessing a change request. Prepare changes for review when publication is outside the authorised scope. Use the [agent brief](AGENT-BRIEF.md) for handoffs.

## Roles

Two **category** roles:

- `bug`: something is broken
- `enhancement`: new feature or improvement

Five **state** roles:

- `needs-triage`: maintainer needs to evaluate
- `needs-info`: waiting on reporter for more information
- `ready-for-agent`: fully specified, ready for independent implementation
- `ready-for-human`: needs human implementation
- `wontfix`: will not be actioned

For a change request, the same states read against the attached code: `ready-for-agent` means a brief is attached and an agent should take the next step on the diff; `ready-for-human` means the next action needs a human. Accepted change requests follow `/engineering-assurance:integrate` (accept a change request).

Apply one disposition state. Record the category using existing issue types or labels when available. Category is independent of the [delivery level](../../references/work-model.md#delivery-levels). If state roles conflict, flag it and ask the maintainer before doing anything else.

These are canonical role names. The actual label strings used in the issue tracker may differ. The mapping should have been provided to you. If the mapping is missing, resolve the relevant readiness value before writing.

State transitions: an unlabeled issue normally goes to `needs-triage` first; from there it moves to `needs-info`, `ready-for-agent`, `ready-for-human`, or `wontfix`. `needs-info` returns to `needs-triage` once the reporter replies. The maintainer can override at any time; flag transitions that look unusual and ask before proceeding.

## Invocation

The maintainer invokes `/triage` and describes what they want in natural language. Interpret the request and act. Examples:

- "Show me anything that needs my attention"
- "Let's look at the linked request" (work item or change request)
- "Move this item to ready-for-agent"
- "What's ready for agents to pick up?"

## Show what needs attention

Query the issue tracker and present three buckets, oldest first:

1. **Unlabeled**: never triaged.
2. **`needs-triage`**: evaluation in progress.
3. **`needs-info` with reporter activity since the last triage notes**: needs re-evaluation.

When change requests are in scope, include external change requests in these buckets and tag each line `[change request]` or `[issue]`. Discovery surfaces only *external* change requests (the tracker config defines who counts as external), so a collaborator's in-flight change request is not triage work. This filter is discovery-only; an explicitly named change request is always triaged regardless of author.

Show counts and a one-line summary per item. Let the maintainer pick.

## Triage a specific issue or change request

1. **Gather context.** Read the full issue or change request (body, comments, labels, author, dates; for a change request, the diff too). Parse any prior triage notes so you don't re-ask resolved questions. [Find the applicable domain glossary and ADRs](../../references/documentation-model.md#discover-domain-documentation). Run two checks against the codebase: (a) **redundancy**: search for an existing implementation of the requested behavior by domain concept (not just the request's wording), and report where you looked. Check for duplicate open issues and link the canonical request. (b) **prior disposition**: search closed issues and relevant decisions by behaviour and domain terms. Surface matching decisions and any changed conditions.

2. **Recommend.** Tell the maintainer your category and state recommendation with reasoning, plus a brief codebase summary relevant to the request (including whether it's already implemented). Wait for direction.

3. **Verify the claim.** Before any grilling, check that the claim holds up. For a bug, reproduce it from the reporter's steps. For a change request, inspect the diff and verify the claimed behaviour against its declared base using an isolated checkout where execution is appropriate. Report what happened: confirmed (with code path), failed, or insufficient detail (a strong `needs-info` signal). A confirmed verification makes a much stronger agent brief.

4. **Grill (if needed).** If the request needs fleshing out, use `/engineering-discovery:grill-with-docs` to clarify it one question at a time. Capture the agreed intent and proposed terminology in the issue or linked proposal.

5. **Apply the outcome:**
   - `ready-for-agent`: post an agent brief comment ([AGENT-BRIEF.md](AGENT-BRIEF.md)).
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

Capture everything resolved during grilling under "established so far" so the work isn't lost. Questions must be specific and actionable, not "please provide more info".

## Resuming a previous session

If prior triage notes exist on the issue or change request, read them, check whether the reporter has answered any outstanding questions, and present an updated picture before continuing. Don't re-ask resolved questions.
