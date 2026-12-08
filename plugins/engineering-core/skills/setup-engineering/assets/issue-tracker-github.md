# Issue tracker · GitHub

**Project** <host and owner/repository>
**Operations** <configured GitHub CLI, API or connector>
**Readiness** <triage role mapping>
**Classification** <work label mapping>
**Templates** <issue templates in `.github/ISSUE_TEMPLATE/`>
**External change requests in triage** <off unless configured, with discovery and write rules if enabled>

- Before you write tracker records, read this guidance and the work labels from the default branch on the remote. A work branch can hold an older copy.
- Resolve work by URL or project-qualified issue ID. Confirm the target project explicitly in forks. A number alone needs the configured project and record type.
- Read and search open and closed issues with their bodies, labels and comments. For the CLI use `gh issue view` and `gh issue list` with `-R <owner/repo>`. Use `gh issue create`, `gh issue edit`, `gh issue comment`, `gh issue close` and `gh issue reopen` in that same project. Record the reason and supporting link before closure.
- Create work with its classification and relationships in the native fields, such as `gh issue create --template Task --label "level:task,nature:enhancement,area:<domain>" --parent <number> --blocked-by <numbers>`. Add `--type <name>` when the organisation has a matching issue type. Change them with `gh issue edit --add-label`, `--parent` and `--add-blocked-by`. Do not repeat them in the body. Write a long body to a file with the file tool and pass `--body-file`.
- Give a blocker's required outcome in the Prerequisites table only when the blocker's own outcome does not state it. Evaluate the outcome independently of closure.
- Use the assignee and a claim comment to record ownership, branch and session where useful. Record release or reassignment in the issue.
- Store decision maps, decision records and proposals as issues or links to durable artefacts. Use the configured relationship and readiness conventions to find open decision records. Keep decision activity and delivery readiness distinct.
- Link change requests and acceptance evidence using the identifiers from the separately configured change-review workflow.
