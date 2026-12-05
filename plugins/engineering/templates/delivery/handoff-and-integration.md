# Handoff and integration

## Session or workstream handoff

```markdown
## Handoff
**Goal and next action** <what to do and the relevant skill>
**Owner** <current or next owner, including a session reference if useful>
**Records** <qualified work, decision, proposal or change links>
**Execution state** <repository, work branch or examined revision and receiving branch>
**Prerequisites and blockers** <what is satisfied, what remains and its owner>
```

Goal, next action and durable source links are essential. Include ownership, execution state and blockers where they affect resumption. Use a portable copy when a session cannot access the authoritative record directly.

## Integration outcome

```markdown
## Integration outcome
**Work and receiving branch** <qualified references>
**Integrated state** <confirmed revision>
**Child dispositions** <accepted work and any held or invalidated work>
**Combined verification** <criterion verdicts and revision-specific evidence>
**Next action** <upward change request, remediation or accepted result>
```

The branch and outcome, integrated revision, combined verification and next action are essential. Include child dispositions for parent integration and remediation details if the combined check fails. A merge followed by a failed tracker write can be resumed from the confirmed merge reference, intended disposition and pending tracker update.
