# Issue tracker · GitLab

**Project** <GitLab host and namespace/project>
**Operations** <configured GitLab CLI, API or connector>
**Readiness** <triage role mapping>
**Classification** <scoped work label mapping>
**Templates** <issue templates in `.gitlab/issue_templates/`>
**External change requests in triage** <off unless configured, with discovery and write rules if enabled>

- Before you write tracker records, read this guidance and the work labels from the default branch on the remote. A work branch can hold an older copy.
- Resolve work by URL or project-qualified issue IID. In GitLab use `namespace/project#42` for an issue and `namespace/project!42` for an MR. When using the CLI outside the target checkout, pass the project URL with `--repo`. [GitLab CLI issue commands](https://docs.gitlab.com/cli/issue/)
- Read and search issues and notes. For the CLI use `glab issue view` and `glab issue list`. Use `glab issue create`, `glab issue update`, `glab issue note`, `glab issue close` and `glab issue reopen`. Record the reason and evidence in a note before closure.
- Record level, nature, area and lane as scoped labels. Use native parent, linked work and blocking relationships when available in the project. Otherwise use explicit references in the work body. Record the prerequisite outcome and establish whether it is usable.
- Record ownership using the assignee and a note when sessions need distinguishing. Release or transfer the claim on the same record.
- Link decision records to their map, with the decision activity and resolution in each record. Store proposals as issues or linked durable artefacts.
- Use the separately configured change-review workflow. A GitLab tracker can be used with a different review host.
