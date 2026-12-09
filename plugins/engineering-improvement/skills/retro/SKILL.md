---
name: retro
description: "Conduct a retrospective on a coding session."
disable-model-invocation: true
license: MIT. See LICENSE.txt for the Engineering and AI Hero notices.
---

The user has asked for a **retrospective**. You are suggesting improvements to the coding agent's **environment** to improve future runs.

## Steps

1. Use the `writing-for-agents` skill in Engineering Improvement (`engineering-improvement`) for proposed changes to agent-facing guidance. If that skill is unavailable, record the proposed change and its evidence for a separate session.

2. Read the primary sources for the session the user specifies. This may mean searching through session logs on this machine. For a workstream, use the configured records to read work items, review findings, revision-linked checks and remediation. If the user supplies no scope, use the current session. Separate observed failures from hypotheses about their cause.

3. Look for candidates for improvement in these categories.

- **Navigation**: how easy was it for the agent to find the right files? Are there hidden dependencies between files? Would a **navigation pointer** make it easier? _Use when_ the session took a long time to find a piece of information.
- **Automated checks**: are there automated checks that could catch errors the agent made? Linting, typing, tests, filesystem linters? Read the repo's own check command first (its `package.json`/build-tool `lint`/`check` scripts, its CI workflow), If a check already exists but is not connected or is silently broken, report that as the finding. Do not propose a new check in its place. Check whether a mistake escaped a missing or ineffective guardrail. _Use when_ an inexpensive check could prevent a demonstrated failure.
- **Coding standards**: should the **reviewer agent** be given a new rule to enforce? Should an existing rule be removed or clarified? Classify the violation first: a **mechanical** one (a fixed syntactic pattern, a banned API, an import pattern, a file-location rule) may warrant a deterministic check in existing tooling. Try the smallest change supported by the evidence. Recommend new enforcement only when a lighter response has proved insufficient or the observed risk justifies it. Reserve `CODING_STANDARDS.md` for **judgement calls** (cross-file consistency, "matches the surrounding style," anything no guardrail could ever substitute for). _Use when_ the reviewer agent failed to catch a mistake.
- **Global AGENTS.md**: are there any steering instructions that should be moved to coding standards (or automated checks) instead? _Use when_ the AGENTS.md file is particularly large - in the repo OR the user's global scope.
- **Tool economy**: did the agent make expensive tool calls that could be simplified? Is there any custom tooling (CLI's, MCP's) that is particularly token-inefficient? _Use when_ the agent made an expensive tool call.
- **No-ops**: look for instructions in steering files that don't modify the agent's behavior. _Use when_ the steering files are large and unwieldy.
- **Information access**: look for opportunities to increase the agent's access to information. Teeing dev server logs, readonly access to third-party services. _Use when_ a required piece of information was not available to the agent.

4. Check whether existing guidance already addresses each candidate. Where it does, identify how to apply or verify it before proposing another rule. Rank the candidates by impact and recurrence. For each, give the observed evidence, a specific change, its intended owner and how to check that it helped. Where implementation is approved, hand it off as ordinary tracked work.

## Reference

### Implementation vs Review

Separate the pressures on implementation and review. The implementation agent has the most **context pressure**. They do the exploration, the coding and the debugging.

The review agent has the least context pressure because it receives a diff. It does not need to explore and often does not need to write code or debug.

Authors follow the relevant standards. Independent review checks the diff against the intended change, repository standards and architectural contracts. It ties findings to locations, scope and revision. It keeps findings separate from proposed fixes.

### Files

You have access to several files in the repo:

- `CLAUDE.md`/`AGENTS.md`: these files are pushed to the context window of any agent working in this repo. They should be used incredibly sparingly, usually only for **navigation pointers** to other files.
- `CODING_STANDARDS.md`: this file is read during review only. Add **navigation pointers** to docs folders if the standards file gets more than 1,000 lines long.
- Docs: use docs as references files, pointed to by other files. Look for existing docs before writing new ones.
- Skills: use skills for docs (since their description goes into the agent's context window), or for user-invoked commands. Follow the advice in the `writing-for-agents` skill.
