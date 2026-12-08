# Issue tracker · shared Markdown

**Shared record root** <one location reachable by all participating sessions>
**Access and updates** <how to resolve and refresh the shared root, and who writes it>
**Readiness** <triage role mapping>
**External change requests in triage** <off unless configured>

Use this layout when establishing a Markdown tracker. For an existing board or file format use the [alternative tracker seed](issue-tracker-other.md).

- Before you write tracker records, read this guidance and the work labels from the default branch on the remote. A work branch can hold an older copy.
- Keep each work item in a Markdown file with a stable ID or a path relative to the shared root. Group proposals, maps and work by initiative where helpful. For example, use `<initiative>/spec.md`, `<initiative>/map.md` and `<initiative>/items/<id>-<slug>.md`.
- Search and read the shared records. Create the next unique ID under the assignment owner's coordination. Edit the authoritative file, keep parent and prerequisite links, record readiness, disposition and the work labels in front matter and append updates under `## History`.
- Record claim, release and reassignment with the owner and relevant branch or session. Keep one assignment owner per workstream. Read the current record before editing.
- Use durable relative references across records and an accessible review link or Git reference for acceptance evidence. Record the accepted or rejected outcome and supporting evidence when closing.
- Configure the root outside disposable implementation worktrees. If a separate Git checkout holds the records, document its synchronisation and conflict handling so participants read the authoritative state before acting.
