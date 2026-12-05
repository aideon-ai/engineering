# Wayfinder records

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

The answer isn't part of the body; it's recorded on resolution (see [Work through the map](SKILL.md#work-through-the-map)). Assets created while resolving a ticket are linked from the issue, not pasted in.
