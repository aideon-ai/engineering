---
name: plan-epics
description: Plan major delivery outcomes from a substantial specification, programme of work, or systemic defect.
license: MIT. See LICENSE.txt for the Engineering and AI Hero notices.
---

# Plan epics

1. Read the proposed specification, including its baseline revision, sources, outcome and scope, intended behaviour and acceptance criteria. Note its constraints, design changes and open decisions. Use it and the current architecture to identify delivery increments that have a measurable outcome. For each candidate, name who can use or evaluate it and what evidence would demonstrate the result. An increment that depends on an open decision is blocked by that decision's record. Hand the decision to the `grill-with-docs` skill in Engineering Discovery (`engineering-discovery`) before you plan work below the increment. If that skill is unavailable, return the handoff for a separate session.
2. Sequence outcomes by hard dependencies and uncertainty. Find the assumption, migration or compatibility risk with the largest effect on later work. Put the smallest verifiable increment that resolves it early. If an effort bound is agreed, use it to choose an increment and state the excluded scope. Give transition states and any required recovery an acceptance point. Use [staged changes](references/staged-changes.md) when dependencies are driven by coexistence or retirement. Skip the Epic level when a smaller item captures the outcome. An Epic is a large delivery outcome, complete when the outcome works at its declared scope.
3. Use the configured work tracker when publishing. Record each [Epic](assets/work-item.md#epic) or return drafts. Record the exact **Branch** and **Receiving branch** of each item as the [work item](assets/work-item.md) sets out. A child's **Receiving branch** is its parent's **Branch**. Each outcome has a definition of done, prerequisites, independently actionable work and evidence that determines whether to proceed. Create only the levels below it that add a useful decision or boundary. A record is ready when another session can locate its authoritative inputs, identify where it can act and determine how to demonstrate success.
