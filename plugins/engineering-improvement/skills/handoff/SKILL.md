---
name: handoff
description: Compact the current conversation into a handoff document for another agent to pick up.
argument-hint: "What will the next session be used for?"
disable-model-invocation: true
license: MIT. See LICENSE.txt for the Engineering and AI Hero notices.
---

Write a handoff document summarising the current conversation so a fresh agent can continue the work. Use the relevant issue, decision or proposal as the durable source of progress. Record any missing material state there when authorised. Save a small portable handoff in the OS temporary directory when a file is useful for moving to another session or tool.

Use the [handoff structure](assets/handoff-and-integration.md#session-or-workstream-handoff). Give the next session its goal and next action. Include the relevant repository and revisions. List unresolved questions or blockers. For delivery, include the issue, receiving branch and change request where they exist. Name the Engineering skills relevant to that next action and the plugin that provides each.

Do not duplicate content already captured in other artifacts (specs, plans, ADRs, issues, commits, diffs). Reference them by path or URL instead.

Redact any sensitive information, such as API keys, passwords or personally identifiable information.

If the user passed arguments, treat them as a description of what the next session will focus on and tailor the doc to it.
