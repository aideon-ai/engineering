---
name: prototype
description: Build a throwaway prototype to answer a design question. Use when the user wants to sanity-check whether a state model or logic feels right, or explore what a UI should look like.
license: MIT. See LICENSE.txt for the Engineering and AI Hero notices.
---

# Prototype

A prototype is **throwaway code that answers a question**. Build what the question needs. State the observation that would distinguish the options and name who will evaluate it. Use an isolated checkout or scratch directory for exploratory code.

## Pick a branch

Identify which question is being answered from the user's prompt and the surrounding code. Ask the user if they are around:

- **"Does this logic / state model feel right?"** Read and follow [LOGIC.md](references/LOGIC.md).
- **"What should this look like?"** Read and follow [UI.md](references/UI.md).

Logic and UI prototypes produce very different artifacts, and the wrong choice wastes the whole prototype. If the question is ambiguous and the user isn't reachable, default to the branch that better matches the surrounding code (a backend module → logic, a page or component → UI). State the assumption at the top of the prototype.

## Rules that apply to both

1. **Throwaway from day one, and clearly marked.** Put the prototype code next to the module or page it is for, so the context is obvious. Name it so a casual reader can see it is a prototype. For throwaway UI routes, use the project's existing routing convention. Do not invent a new top-level structure.
2. **Trivial to run.** Start a UI prototype with one command in the project's task runner, such as `pnpm <name>`, `python <path>` or `bun <path>`. For a logic demo, the user double-clicks one HTML file. Either way, the user can start it without setup.
3. **No persistence by default.** Store state in memory. Use persistence only when the prototype is _checking_ it. If the question explicitly involves a database, hit a scratch DB or a local file with a clear "PROTOTYPE, wipe me" name.
4. **Skip the polish.** Don't write tests or abstractions, and add only the error handling that makes the prototype _runnable_, so you learn something fast.
5. **Surface the state.** After every action (logic) or on every variant switch (UI), print or render the full relevant state so the user can see what changed.
6. **Capture it when done.** Record the question, how to run the experiment, observations, verdict and remaining uncertainty on the decision record that holds the question, or on the proposal. When reproducing the result matters, retain the artefact at an accessible revision or as an attachment and link it from the record. Hand validated behaviour to the `specify` skill in Engineering Design (`engineering-design`) or the `implement` skill in Engineering Delivery (`engineering-delivery`) for delivery through a reviewed change request. Give it the record, the observed behaviour, the verdict and the remaining uncertainty. If that skill is unavailable, return the handoff for a separate session.
