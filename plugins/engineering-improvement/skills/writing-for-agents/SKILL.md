---
name: writing-for-agents
description: Writing documents for agents. Use when creating or editing skills, or modifying AGENTS.md or CLAUDE.md.
license: MIT. See LICENSE.txt for the Engineering and AI Hero notices.
---

Reference for writing any document an agent consumes, such as a skill, an `AGENTS.md` / `CLAUDE.md` or a doc reached by a pointer. The packaging differs, but the writing is the same. The same levers make each one predictable. Predictable means that the agent follows the same _process_ every run, even when the output differs.

When the document you're writing is a skill, read [`SKILL-MECHANICS.md`](references/SKILL-MECHANICS.md) for frontmatter, invocation choice and router skills.

## Context pointers

A **context pointer** is a reference held in the agent's context that refers to some out-of-context material and encodes the condition for reaching it. A skill's description is one. A line in `AGENTS.md` that refers to a doc is the same kind of object. The pointer's _wording_, not its target, decides when the agent reaches the material, and how reliably. A must-have target behind a weakly worded pointer is a variance bug: sharpen the wording first, and inline the material only if sharpening fails.

A pointer states what the material is and lists the **branches** that should trigger reaching it (a branch is a distinct case the document handles, so different runs take different paths through it). Every word of an always-loaded pointer has a cost on every turn. Prune it even harder than the body.

- **Front-load the leading word**: the pointer is where it does its triggering work.
- **One trigger per branch.** Synonyms that rename one branch are one branch written twice. Collapse them and keep only distinct branches.
- **Cut identity the body already states.**

## Context load and cognitive load

Each document and pointer you add spends context load or cognitive load.

- **Context load** is the cost of always-loaded material on the agent's window: an `AGENTS.md` line, a skill description or anything else that is in context on every turn. It uses tokens and attention whether or not it fires.
- **Cognitive load** is the cost on the human, who must know which documents exist and when to use each. The human is the index. Do not simply minimise it, because it is the price of human agency. Spend it where human judgement matters, and remove it where it does not.

Material reached only through a pointer escapes context load at the price of the pointer's own line. Material with no pointer at all depends entirely on cognitive load.

## Information hierarchy

A document has two content types. **Steps** are the ordered actions the agent performs. **Reference** is definitions, rules and facts consulted on demand. A document can be all steps (a recipe), all reference (a review's rules, this skill) or both. The core decision is where each piece goes on the **information hierarchy**. This is a ladder ranked by how immediately the agent needs the material.

1. **In-file step** is the primary tier: what the agent does, in order.
2. **In-file reference** is consulted on demand. It is often a flat peer-set, such as every rule of a review on one rung. That arrangement is acceptable.
3. **Disclosed reference** is pushed out into a separate file, reached by a context pointer, loaded only when the pointer fires. It ranges from a sibling file in the same folder to fully external reference that any document can point at.

If you push too little down, the top of the document bloats. If you push too much, you hide material the agent needs. The decision is the balance between the two.

**Progressive disclosure** moves material down the ladder (out of the main file and behind a pointer) so the top is easy to read. Its main purpose is to protect the hierarchy. Token savings come second. Branching is the cleanest disclosure test: inline what every branch needs, and push behind a pointer what only some branches reach. When a document has steps, in-file reference that should be disclosed hides them, and the agent then attends to them only some of the time. This affects variance as well as legibility.

**Co-location** applies within a file. The ladder sets _how far down_ a piece goes, and co-location sets _what is beside it_ there. Keep a concept's definition, rules and caveats under one heading so the agent reads each part with its related parts. Test it this way. The document should read like documentation written for the agent. Grouped material reads that way, and scattered material does not. (This differs from duplication. Duplication repeats one meaning in two places. Scattering breaks one meaning across many places.)

**Sprawl** is the failure mode here. The document is too long, even when every line is live and unique. Attention thins across the excess, and every extra line is one more to keep relevant. To fix it, use the ladder. Disclose reference behind pointers, and split by branch or sequence so each path contains only what it needs.

## Steps and completion criteria

Every step ends on a **completion criterion**, the condition that tells the agent the work is done. Clarity and demand make it a lever.

- **Clarity**: can the agent tell done from not-done? A vague bound ("understanding reached") invites **premature completion**. The agent ends the step before it is done, because its attention slips to _being done_. The visible steps still ahead (the **post-completion steps**) supply the pull. The criterion's clarity is the resistance. Defend in this order. **Sharpen the bound first**, which is local and cheap. Only if it is irreducibly fuzzy and you observe the rush, hide the later steps by splitting the sequence. Hiding only works across a real context boundary, such as a hand-off or a subagent dispatch. An inline call leaves the later steps in context and clears nothing.
- **Demand**: how much it requires. "Every modified model accounted for" forces thorough work where "produce a change list" does not. Demand drives **legwork** (the digging the agent does within the work, latent in the wording rather than written as its own step), and it is not step-bound: "every rule applied" binds a body of flat reference just as "every step done" binds a sequence. So an all-reference document still has an exhaustiveness bar.

The strongest criteria are both checkable and exhaustive.

When a page serves conflicting reader needs, identify what the reader needs next. Use a tutorial for a guided first experience and a how-to for a known task. Use reference for authoritative facts and explanation for reasoning or trade-offs. Split conflicting purposes where that helps discovery. Link authoritative project material from the instruction that uses it.

## When to split

Splitting one document into two spends one of the two loads, so split only when the cut justifies that cost.

- **By sequence**: split a run of steps where the post-completion steps tempt the agent to rush the one in front of it. Keeping them out of view drives more legwork on the current task. Beware the reverse: merging sequences exposes each step's later steps to what follows, inviting premature completion.
- **By invocation**, skill-specific: see [`SKILL-MECHANICS.md`](references/SKILL-MECHANICS.md).

## Leading words

A **leading word** is a compact concept already present in the model's pretraining that the agent thinks with while running the document (_lesson_, _fog of war_, _tracer bullets_). Repeat it as a token and not as a sentence. It then accumulates a distributed definition and anchors a whole region of behaviour in the fewest tokens, by recruiting priors the model already holds. Coining your own works if you define it clearly, but a made-up word recruits no priors. You pay in definition tokens for what a pretrained word gives free. Use an existing word first.

It anchors twice. In the body, _execution_: the agent uses the same behaviour every time the word appears, and inside flat reference it focuses attention on a class of thing to look for. In a pointer, _invocation_: when the same word appears in your prompts, your docs and your codebase, the agent links that shared language to the material and finds it more reliably.

Hunt for opportunities to refactor with leading words. A triad spelled out at three sites, a pointer spending a sentence to gesture at one idea. Each is a passage that one token can replace.

- "fast, deterministic, low-overhead" → _tight_ (a _tight_ loop).
- "a loop you believe in" → _red_. This turns a fuzzy gate into a binary observable state (the loop goes _red_ on the bug, or it doesn't).

This gives fewer tokens and a sharper hook for the agent's thinking. Assume every document contains restatements that leading words can replace. Go find them.

**Negation** is the failure mode beside this lever: steering by prohibition drags the forbidden behaviour into context and makes it _more_ available, not less. _Don't think of an elephant_, and the elephant is all there is; the negation is a weak modifier the strongly-activated concept overruns, so the ban half-reads as an instruction to do the thing. Prompt the **positive**: state the target behaviour ("write one-line comments") so the banned one is never spoken. A prohibition is justified only as a hard guardrail you cannot phrase positively. Even then, pair it with the positive target so attention goes to what to do.

## Pruning

- Keep each meaning in a **single source of truth**: one authoritative place, so changing the behaviour is a one-place edit. **Duplication** (the same meaning in more than one place) costs maintenance and tokens, and inflates a meaning's prominence on the ladder past its real rank. (It is the accidental inverse of a leading word, which repeats a token on purpose and does not repeat the meaning.)
- The **environment** is a source of truth too (`package.json` scripts, config files, the directory layout, `--help` output), and a document that restates it is a **cache**: a copy of a lookup, justified only when the lookup is expensive. Cache what the agent cannot find by looking: the unwritten convention, the reason behind a choice, the gotcha that config files do not show. Leave the one-file, one-command lookups to the environment, where they cannot go stale.
- Check every line for **relevance**: does it still bear on what the document does? A line loses relevance by never bearing on the task (mere exposition, or a branch that should be disclosed) or by going stale as the behaviour or world it describes changes. Shorter documents are easier to keep relevant. Without a pruning discipline the default fate is **sediment**: stale layers that settle because adding feels safe and removing feels risky, until you must core down through them to find what is still live.
- Hunt **no-ops** sentence by sentence: an instruction the model already obeys by default pays load to say nothing. The test is whether it changes behaviour compared with the default. It is relative to the model and not to the reader. People who disagree about a no-op disagree about the default. They settle it by running the document. When a sentence fails, delete the whole sentence rather than trim words from it. The test also applies to leading words. A word too weak to change the default (_be thorough_ when the agent is already thorough-ish) is a no-op. The fix is a stronger word (_relentless_) with the same technique.
