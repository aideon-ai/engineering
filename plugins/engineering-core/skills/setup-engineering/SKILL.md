---
name: setup-engineering
description: Discover and establish Engineering conventions for a greenfield repository or existing application.
disable-model-invocation: true
license: MIT. See LICENSE.txt for the Engineering and AI Hero notices.
---

# Setup Engineering

## Inspect

Identify the actual repository and its default and receiving branches. Inspect Git remotes and fork relationships, the agent entry points at the repository root, existing engineering docs, tracker references, local work records, branch policy and project checks. Look for workspace manifests and domain-local requirements, contracts, glossaries and ADRs. Follow existing pointers before inferring conventions. Identify the work tracker and the change review surface separately.

## Recommend

Present findings and propose defaults backed by the repository. Ask only about unsettled choices that affect execution. Reuse a confirmed tracker and review process. If there is no tracker, offer the local seed with an agreed shared home. Map existing readiness states to the canonical roles. Map existing labels and issue types to the work labels, and propose labels for the missing levels, natures, domains and shared resources. Use the discovered domain layout, or recommend one discovery point with local records where the repository has multiple domains. Derive verification from build scripts and CI.

Record the default receiving branch for root changes and the branch naming convention. State that each work item records its own **Branch** and its parent's **Branch** as its **Receiving branch**, and that agents use those fields as written. Check the [Git lifecycle rules](references/git-lifecycle.md) for merge confirmation, recovery and history retention before drafting the Git workflow.

Select seeds for missing guidance.

| Area | Seeds |
| --- | --- |
| Work tracking | [GitHub](assets/issue-tracker-github.md), [GitLab](assets/issue-tracker-gitlab.md), [local Markdown](assets/issue-tracker-local.md), [existing alternative tracker](assets/issue-tracker-other.md) |
| Readiness | [Triage roles](assets/triage-labels.md) |
| Classification | [Work labels](assets/work-labels.md) and [issue templates](assets/issue-templates.md) |
| Git and review | [Git workflow](assets/git-workflow.md), with separate guidance for GitHub, GitLab and local review |
| Documentation and checks | [Domain discovery](assets/domain.md) and [verification](assets/verification.md) |

## Preview and apply

Show the proposed files or updates and the [entry-point pointers](assets/agent-entry-point.md). Reuse existing locations and update their pointers in place. Identify any remaining decisions, what can proceed and any proposed remote writes separately. Apply the authorised changes. Preserve existing repository guidance, architecture, backlogs and tracker conventions. Check the actual project and authority before any authorised remote write.

## Check and repeat

Follow the entry point from a fresh worktree. Resolve a work reference, its review destination, the relevant domain docs and at least one applicable check. For local records, confirm that participating sessions reach the same authoritative records outside disposable worktrees. Report any capability that remains unavailable and its fallback or owner. On repeat runs, reread existing guidance and edit only changed decisions or missing discovery pointers.
