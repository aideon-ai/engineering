# Git workflow

## Git execution

**Authoritative repository and default branch** <repo or remote and branch>
**Worktree and branch conventions** <paths, naming and publishing or sharing refs>
**Receiving branches** <default for root work, and who owns acceptance on each. Each work item records its own **Branch** and its parent's **Branch** as its **Receiving branch**, and agents use those fields as written.>
**Merge and history** <allowed strategies, retention refs and when it is safe to delete branches>

## Change review

**Provider and project** <GitHub, GitLab, local or other configured review surface>
**Submission and reads** <how to submit and find the change, head, diff and receiving revision>
**Checks and review records** <where evidence and reviewer findings are recorded>
**Acceptance and merge** <authority, merge operation and how to confirm the result>
**Tracker handoff** <where to link the change and record accepted disposition after merge>

Use the applicable example to fill this section.

### GitHub review

Use the configured connector, API or `gh pr` in the verified repository. Supply the intended base on creation. Read the current diff, head, target and checks before review or merge. Retain the PR link and confirmed receiving-branch result. Use plain references where default-branch auto-closure would bypass the intended acceptance or where tracking is separate.

### GitLab review

Use the configured connector, API or `glab mr` in the verified project. Set the target branch explicitly. Read the current diff, head, target, pipeline and review status. Record the merged MR and receiving-branch result before updating the work item, including when tracking elsewhere. [GitLab CLI merge request commands](https://docs.gitlab.com/cli/mr/)

### Local review

Share the proposed change through a reachable Git ref or reviewable patch, with the head, receiving branch and examined base recorded. Store the change request and findings in an agreed shared location. The receiving owner checks the actual candidate, performs the accepted Git merge and records the resulting revision. Check for unpublished work, dependent branches and retained historical revisions before removing temporary refs. Record accepted evidence-only work in the tracker.
