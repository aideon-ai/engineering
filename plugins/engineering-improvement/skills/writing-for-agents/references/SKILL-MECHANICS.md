# Skill mechanics

The skill-specific branch of [`writing-for-agents`](../SKILL.md). It covers what changes when the document is a skill, such as the frontmatter, the invocation choice and router skills. Everything else about writing it is the universal reference in `SKILL.md`.

## Invocation

Each choice trades one load for the other.

- A **model-invoked** skill keeps a `description`, so the agent can fire it autonomously, and other skills can reach it. You can still type its name. Model invocation always _includes_ user invocation. A description adds agent discovery and does not remove the human's access. The description is the skill's top-level context pointer, forced to stay loaded at all times: permanent context load in exchange for discoverability. A model-invoked skill whose content is all reference is also one home for shared reference: another skill can invoke it, so reference needed by several skills is stored in one place. Mechanics: omit `disable-model-invocation`, and write a model-facing description that contains the trigger branches (the pointer-writing rules in `SKILL.md` apply in full).
- A **user-invoked** skill strips the description from the agent's reach: only the human typing its name can invoke it, and no other skill can. Zero context load, but it spends cognitive load: you are the index that must remember it exists. Mechanics: set `disable-model-invocation: true`; the `description` becomes human-facing: a one-line summary, trigger lists stripped.

Pick model-invocation only when the agent must invoke the skill on its own, or another skill must. If it only ever fires by hand, make it user-invoked and avoid the context load.

Shared reference that two user-invoked skills both need can live in neither: with no descriptions, neither can fire the other. Push it to a plain file outside the skill system: external reference any skill can point at.

## Splitting by invocation

The invocation cut of splitting (`SKILL.md` describes the sequence cut): split off a model-invoked skill when you have a distinct leading word that should trigger it on its own (a trigger word you actually use in your prompts), or another skill must reach it. You pay context load for the new always-loaded description, so independent invocation must justify that cost.

## Router skills

When user-invoked skills multiply past what you can remember, use a **router skill** to reduce the cognitive load. A router skill is one user-invoked skill that lists the others and when to use each. The human then remembers one skill instead of many. A router can only suggest the other skills and cannot invoke them. User-invoked skills have no description, so only the human can invoke them.
