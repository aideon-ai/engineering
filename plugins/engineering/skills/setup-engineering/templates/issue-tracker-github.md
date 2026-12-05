# Issue tracker · GitHub

**Project** <host and owner/repository>
**Operations** <configured GitHub CLI, API or connector>
**Readiness** <triage role mapping>
**External change requests in triage** <off unless configured, with discovery and write rules if enabled>

- Resolve work by URL or project-qualified issue ID. Confirm the target project explicitly in forks. A number alone needs the configured project and record type.
- Read and search open and closed issues with their bodies, labels and comments. For the CLI use `gh issue view` and `gh issue list` with `-R <owner/repo>`. Use `gh issue create`, `gh issue edit`, `gh issue comment`, `gh issue close` and `gh issue reopen` in that same project. Record the reason and supporting link before closure.
- Use native parent and blocking relationships where supported. Otherwise record explicit parent and blocker links. Name the required outcome beside each blocker and evaluate it independently of closure.
- Use the assignee and a claim comment to record ownership, branch and session where useful. Record release or reassignment in the issue.
- Store decision maps, decision records and proposals as issues or links to durable artefacts. Use the configured relationship and readiness conventions to find open decision records. Keep decision activity and delivery readiness distinct.
- Link change requests and acceptance evidence using the identifiers from the separately configured change-review workflow.
