---
name: wayfinder
description: Plan a huge chunk of work (more than one agent session can hold) as a shared map of decision tickets on your issue tracker, and resolve them one at a time until the way to the destination is clear.
disable-model-invocation: true
---

A loose idea has arrived, too big for one agent session, and wrapped in fog: the way from here to the **destination** isn't visible yet. Wayfinding is about finding that way, not charging at the destination. This skill charts the way as a **shared map** on the repo's issue tracker, then works its **decision tickets** (questions whose resolution is a decision, not slices of a build to execute) one at a time until the route is clear.

The destination varies per effort, and naming it is the first act of charting: it shapes every ticket. It might be a spec to hand off and iterate on, a decision to lock before planning starts, or a change made in place like a data-structure migration. Use a map when the decisions depend on one another and span sessions.

Use the repository’s tracker guidance to resolve work references, relationships and ownership. Consult domain documentation guidance when the questions depend on current architecture or behaviour.

## Decide before planning delivery

A map holds decision work. A decision can constrain or invalidate a proposal before there are any Epics, Features, Stories or Tasks. Keep questions and their evidence in the decision records. When the route is clear, give [specify](../specify/SKILL.md) the linked resolutions, relevant baseline, constraints and any uncertainty the delivery work can carry safely.

## Refer by name

Every map and ticket has a **name** taken from its title. In narration and the map's Decisions so far, use the title as the link text so readers can distinguish related decisions. Preserve stable identifiers in links or native relationships.

## The Map

Store the map and its decision records in the configured tracker. Use the repository’s wayfinding conventions for labels and relationships. When none exist, use descriptive titles, native sub-issues and blocking relationships where available, and explicit links otherwise.

The map is an **index**, not a store. It lists the decisions made and points at the tickets that hold their detail; a decision lives in exactly one place, its ticket, so the map never restates it, only gists it and links.

### The map body

Read this overview once per session. Discover open tickets through native child relationships or an explicit index when the tracker has no child query. The destination and the way to discover decision records are essential. Notes, decision summaries, fog and exclusions belong in the map when they help a later session.

```markdown
## Destination

<what reaching the end of this map looks like: the spec, decision, or change this effort is finding its way to. One or two lines; every session orients to it before choosing a ticket.>

## Notes

<domain; skills every session should consult; standing preferences for this effort>

## Decisions so far

<!-- the index: one line per closed ticket, enough to judge relevance, then zoom the link for the detail the ticket holds -->

- [<closed ticket title>](link): <one-line gist of the answer>

## Not yet specified

<!-- see "Fog of war": in-scope fog you can't ticket yet; graduates as the frontier advances -->

## Out of scope

<!-- see "Out of scope": work ruled beyond the destination; closed, never graduates -->
```

### Tickets

Each ticket is a **child decision record** of the map with a stable tracker or document identifier. The map relationship and focused question are essential. Record prerequisite outcomes and ownership when applicable. A resolved decision needs an answer, its source or evidence, and its disposition.

```markdown
## Question

<the decision or investigation this ticket resolves>
```

Record the activity (research, prototype, grilling or prerequisite) using the repository's convention. Keep delivery readiness labels for delivery work. Use [to-questionnaire](../to-questionnaire/SKILL.md) when a stakeholder needs a document they can answer asynchronously.

A session claims a ticket using the tracker convention before resolving it. Check existing ownership and re-read the issue before claiming. If sessions share a tracker identity, record a short work or session reference. A claim communicates intent and does not provide atomic locking.

A question is unblocked when the required upstream answers are usable. A closed issue can represent a scope exclusion or an invalidated answer. Use native blocking links where available. The **frontier** is the set of open, unblocked, unclaimed questions.

The answer isn't part of the body; it's recorded on resolution (see [Work through the map](#work-through-the-map)). Assets created while resolving a ticket are linked from the issue, not pasted in.

## Ticket Types

Every ticket is either **HITL** (human in the loop, worked _with_ a human who speaks for themselves) or **AFK**, driven by the agent alone. A HITL ticket only resolves through that live exchange; the agent never stands in for the human's side of it (a grilling agent that answers its own questions has broken this).

- **Research** (AFK): Reading documentation, third-party APIs, or local resources like knowledge bases to surface a fact a decision waits on. Use [research](../research/SKILL.md) directly or delegate it when authorised. Use when knowledge outside the current working directory is required.
- **Prototype** (HITL): Raise the fidelity of the discussion by making a cheap, rough, concrete artifact to react to (an outline, a rough take, a stub, or UI/logic code) using [prototype](../prototype/SKILL.md). Record the question, then link the prototype and its observed outcome to the decision. Use when "how should it look" or "how should it behave" is the key question.
- **Grilling** (HITL): Conversation. The default case. Use [grill-with-docs](../grill-with-docs/SKILL.md) or [grill-me](../grill-me/SKILL.md) as appropriate.
- **Prerequisite** (HITL or AFK): Manual work that must happen before a _decision_ can be made: nothing to decide, prototype, or research, but the discussion is blocked until it's done. Signing up for a service so its API can be judged, provisioning access, moving data so its shape can be seen. This is the one type that _does_ rather than decides, and it earns its place by unblocking a decision, not by delivering the destination. The agent drives it alone where it can (AFK); otherwise it hands the human a precise checklist (HITL). Resolved when the work is done; the answer records what was done and any resulting facts (credentials location, new URLs, row counts) later tickets depend on. Never record a credential value.

## Fog of war

The map is _deliberately_ incomplete: don't chart what you can't yet see. Beyond the live tickets lies the **fog of war**: the dim view of decisions and investigations you can tell are coming but can't yet pin down, because they hang on questions still open. Resolving a ticket clears the fog ahead of it, graduating whatever's now specifiable into fresh tickets, one at a time, until the way to the destination is clear and no tickets remain.

The map's **Not yet specified** section is where that dim view is written down: the suspected question, the area to revisit later. It's the undiscovered frontier _toward_ the destination: everything here is in scope, just not sharp enough to ticket. Write as loosely or as fully as the view allows; it doubles as a signpost for collaborators reading where the effort is headed.

**Fog or ticket?** The test is whether you can state the question precisely now, _not_ whether you can answer it now.

- **Ticket when** the question is already sharp, even if it's blocked and you can't act on it yet.
- **Not yet specified when** you can't yet phrase it that sharply. Don't pre-slice the fog into ticket-sized pieces: it's coarser than a ticket, and one patch may graduate into several tickets, or none, once the frontier reaches it.

**Not yet specified** excludes what's already decided (Decisions so far), what's already a live ticket, and what's out of scope (the next section).

## Out of scope

Fog only ever gathers _toward_ the destination. The destination fixes the scope, so work beyond it is **out of scope**: it isn't fog, and it doesn't belong in **Not yet specified**. It gets its own **Out of scope** section on the map: work you've consciously ruled out of _this_ effort. Scope, not sharpness, lands it here.

Out-of-scope work never graduates (the frontier stops at the destination), so it returns only if the destination is redrawn, and then as a fresh effort, not a resumption.

Ruling something out of scope is a scoping act, not a step on the route. When a ticket that already exists turns out to sit past the destination (mis-scoped in while charting, or exposed by a resolution), **close it** (a closed ticket is unambiguously off the frontier) and leave one line in the **Out of scope** section: the gist plus why it's out of scope, linking the closed ticket. It stays out of **Decisions so far**, which records the route actually walked; a scope boundary isn't a step on it.

## Invocation

Chart or resume a map. Resolve one substantial decision at a time so the relevant context fits. Independent research can run separately where authorised. Use tracker write operations only within the authorised scope.

### Chart the map

User invokes with a loose idea.

1. **Name the destination.** Use [grill-with-docs](../grill-with-docs/SKILL.md) to pin down what this map is finding its way to: the spec, decision, or change. The destination fixes the scope, so it's settled first.
2. **Map the frontier.** Grill again, **breadth-first** this time: fan out across the whole space rather than deep on any one thread, surfacing the open decisions and the first steps takeable now. **If this surfaces no fog** (the way to the destination is already clear, the whole journey small enough for one session), you don't need a map. Stop and ask the user how they'd like to proceed.
3. **Create the map** using the repository’s conventions: Destination and Notes filled in, Decisions-so-far empty, the fog sketched into **Not yet specified**.
4. **Create the tickets you can specify now** as child issues of the map, then wire blocking edges in a **second pass** (issues need ids before they can reference each other). Write cross-references in that pass too, with real ids: unresolved placeholders can point to the wrong record. Wiring sorts them into the frontier and the blocked; everything you can't yet specify stays in the fog: the **Not yet specified** section.
5. Hand unblocked research to a fresh session where useful and authorised, or record that it is available. Link findings from the relevant question.
6. Return the map and the questions that can be resolved now.

### Work through the map

User invokes with a map (qualified tracker or document reference). A ticket is **optional**: without one, you pick the next decision, not the user.

1. Load the **map**: the low-res view, not every ticket body.
2. Choose the ticket. If the user named one, inspect its state, ownership and blockers first. Otherwise take the first frontier ticket in order. Surface a missing prerequisite or active claim before starting. **Claim it** using the convention above before starting assigned work. In a read-only session, report the proposed claim with the resolution handoff.
3. Resolve it using the recorded activity. **Zoom as needed**: read a linked prerequisite or evidence source in full when the answer depends on it. Use the technical reasoning technique for that activity. For a question that needs human judgement, record the actual decision owner's response.
4. Record the resolution and evidence on the question, then close it when the outcome is agreed. Add a short link to the map's decision index. When several sessions edit the map, re-read it before publishing updates and preserve other sessions' changes.
5. Add newly answerable questions using the same create-then-wire sequence. Move a question out of “Not yet specified” once it has an issue. Record exclusions and their reasons. Use [handoff](../handoff/SKILL.md) where someone needs more context to resume.

## Reopen a decision

When new evidence invalidates an assumption, link it from the affected question and reopen the issue or link a replacement. Preserve the earlier reasoning. Mark the map entry as under reconsideration, revisit dependent decisions and update any proposal that cited the old answer. If delivery has started, notify affected work and apply the [Git lifecycle](../../references/git-lifecycle.md#when-work-changes) to scope and evidence changes. Use the [documentation model](../../references/documentation-model.md) for any current-state changes that follow.
