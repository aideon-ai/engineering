# Engineering

Skills for planning and delivering changes across independent coding sessions, especially in monorepos. Start with the [product specification](PRODUCT.md) for intent, workflows and the skill map.

## Install

```sh
claude plugin marketplace add fenrick/claude-skills
claude plugin install engineering@jolyon-skills
```

Select a skill by the work you need to do. In Claude Code, for example, invoke `/engineering:plan-tasks`. In other environments, supply the selected `SKILL.md` and keep the installed package readable so the agent can open its linked references. Skill links resolve from the skill file's directory. Allow the agent to read the installed plugin directory when the host restricts file access.

Start with the [Engineering guide](skills/engineering-guide/SKILL.md) to choose a route, or [setup](skills/setup-engineering/SKILL.md) to establish project conventions. The [product specification](PRODUCT.md) maps all 28 independently invocable skills.

## Design references

| Reference | Open when |
| --- | --- |
| [Principles](references/principles.md) | Choosing the scope of process, assigning responsibilities or setting up the methodology. |
| [Work model](references/work-model.md) | Defining an issue, deciding how far to decompose work or recording dependencies. |
| [Domain model](references/domain-model.md) | Allocating responsibilities, designing a contract or sizing a domain. |
| [Documentation model](references/documentation-model.md) | Writing proposed specifications, current requirements, glossary entries or ADRs, or retrieving historical decisions. |
| [Git lifecycle](references/git-lifecycle.md) | Establishing an execution branch, preparing a PR, integrating, accepting or closing work. |
| [Verification](references/verification.md) | Reviewing a change, verifying an outcome or deciding whether existing evidence still applies. |

The [evaluation guide](https://github.com/fenrick/claude-skills/tree/main/tests/engineering) lives in the source repository.

Engineering packages the skills and support files needed for standalone use. See [AI Hero provenance](UPSTREAM.md) and the [upstream MIT notice](LICENSE-AI-HERO).
