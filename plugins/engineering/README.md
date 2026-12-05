# Engineering

Skills for planning and delivering changes across independent coding sessions, especially in monorepos. Start with the [product specification](PRODUCT.md) for intent, workflows and the skill map.

## Install

```sh
claude plugin marketplace add aideon-ai/engineering
claude plugin install engineering@aideon-engineering
```

Select a skill by the work you need to do. With Engineering 0.6.0 installed in Claude Code, invoke `/engineering-planning:plan-tasks`. In other environments, supply the selected `SKILL.md` and give the agent read access to the installed package and its linked references. Skill links resolve from the skill file's directory. Allow the agent to read the installed plugin directory when the host restricts file access.

Start with the [Engineering guide](skills/engineering-guide/SKILL.md) to choose a route, or [setup](skills/setup-engineering/SKILL.md) to establish project conventions. The [product specification](PRODUCT.md) maps all 28 independently invocable skills.

## Human guides

- [Getting started](docs/getting-started.md) walks through setup and an initial change.
- [Choosing a workflow](docs/choosing-a-workflow.md) covers entry points, shortcuts and session boundaries.
- [Architecture and requirements](docs/architecture-and-requirements.md) explains domains, contracts and canonical records.
- [Parallel delivery](docs/parallel-delivery.md) guides decomposition, independent execution and integration.
- [Quality and acceptance](docs/quality-and-acceptance.md) explains how review, verification and acceptance use evidence.
- [Worked workflows](docs/examples.md) illustrate a defect, substantial enhancement, migration and uncertain initiative.

## Templates and repository configuration

Skills link to the structures they produce or consume. Use the [work item](templates/work/work-item.md), [proposed specification](templates/requirements/proposed-specification.md), [domain and interface](templates/architecture/domain-and-interface.md), and [review and verification](templates/delivery/review-and-verification.md) structures with the repository’s existing records. See the completed [small defect](templates/examples/small-defect.md), [cross-domain delivery](templates/examples/cross-domain.md) and [domain, contract and ADR](templates/examples/domain-contract-adr.md) examples.

[Repository guidance](references/principles.md#discover-repository-configuration) identifies the tracker, triage roles, Git workflow and change review, domain documentation and verification commands. Use the [setup seeds](skills/setup-engineering/SKILL.md#recommend) to fill gaps. Tracker and review services can differ.

## Design references

| Reference | Open when |
| --- | --- |
| [Principles](references/principles.md) | Choosing the scope of process, assigning responsibilities or setting up the methodology. |
| [Work model](references/work-model.md) | Defining an issue, deciding how far to decompose work or recording dependencies. |
| [Domain model](references/domain-model.md) | Allocating responsibilities, designing a contract or sizing a domain. |
| [Documentation model](references/documentation-model.md) | Writing proposed specifications, current requirements, glossary entries or ADRs, or retrieving historical decisions. |
| [Git lifecycle](references/git-lifecycle.md) | Establishing an execution branch, preparing a change request, integrating, accepting or closing work. |
| [Verification](references/verification.md) | Reviewing a change, verifying an outcome or deciding whether existing evidence still applies. |

The [evaluation guide](https://github.com/aideon-ai/engineering/tree/main/tests/engineering) describes the regression suite and the recorded trials.

Engineering packages the skills and support files needed for standalone use. See [AI Hero provenance](UPSTREAM.md) and the [upstream MIT notice](LICENSE-AI-HERO).
