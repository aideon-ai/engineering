# Engineering

Engineering is a model-independent set of skills for understanding software, designing domain boundaries and delivering changes across independent coding sessions. It uses structured handoffs, recursive Git integration and independent verification. Work tracking and change review use each project's existing tools.

This repository is the marketplace. Each plugin is a directory under [`plugins/`](plugins), and each skill is a self-contained [Agent Skills](https://agentskills.io/) directory. Agents install the files committed here. There is no build step.

## Install

### Claude Code

```sh
claude plugin marketplace add aideon-ai/engineering
claude plugin install engineering@aideon-engineering
```

The `engineering` bundle installs the seven specialist plugins. To install one specialist, use its name, as in `claude plugin install engineering-assurance@aideon-engineering`. Run `/engineering-core:engineering-guide` to choose an activity, or `/engineering-core:setup-engineering` to establish repository conventions.

### Codex

```sh
codex plugin marketplace add aideon-ai/engineering
codex plugin add engineering-assurance@aideon-engineering
```

Codex does not resolve plugin dependencies. Install each specialist you need. Mention a skill as `$engineering-assurance:verify`.

### OpenCode and other agents

```sh
npx skills add aideon-ai/engineering --skill verify --agent opencode
```

The [skills installer](https://github.com/vercel-labs/skills) copies each selected skill and its supporting files into the agent's skill directory. OpenCode can also read a local clone: add its `plugins` directory to the `skills` list in `opencode.json`.

### Choose a version

`main` contains the current release. Each release has a tag, such as `v0.7.2`. To stay on a release, add the marketplace with that tag:

```sh
claude plugin marketplace add aideon-ai/engineering@v0.7.2
codex plugin marketplace add aideon-ai/engineering --ref v0.7.2
npx skills add aideon-ai/engineering@v0.7.2 --skill verify
```

A marketplace added without a tag follows `main`. In Claude Code, refresh the marketplace, then update each installed plugin. Updating the `engineering` bundle doesn't update the specialists it installed.

```sh
claude plugin marketplace update aideon-engineering
for plugin in engineering engineering-core engineering-discovery engineering-design engineering-planning engineering-delivery engineering-assurance engineering-improvement; do
  claude plugin update "$plugin@aideon-engineering"
done
```

Restart Claude Code to load the updated plugins. In Codex, refresh the marketplace with `codex plugin marketplace upgrade aideon-engineering`. To move a pinned installation to another release, remove the marketplace and add it again with the new tag.

## Plugins

| Plugin | Skills |
| --- | --- |
| [`engineering-core`](plugins/engineering-core) | `engineering-guide`, `setup-engineering`, `intake`, `triage` |
| [`engineering-discovery`](plugins/engineering-discovery) | `grilling`, `grill-me`, `grill-with-docs`, `wayfinder`, `research`, `prototype`, `diagnosing-bugs`, `to-questionnaire` |
| [`engineering-design`](plugins/engineering-design) | `specify`, `design-domains`, `improve-codebase-architecture` |
| [`engineering-planning`](plugins/engineering-planning) | `plan-epics`, `plan-features`, `define-stories`, `plan-tasks` |
| [`engineering-delivery`](plugins/engineering-delivery) | `manage-workstream`, `implement`, `tdd` |
| [`engineering-assurance`](plugins/engineering-assurance) | `code-review`, `verify`, `integrate` |
| [`engineering-improvement`](plugins/engineering-improvement) | `handoff`, `writing-for-agents`, `retro` |
| [`engineering`](plugins/engineering) | Claude Code bundle that depends on the seven specialists |

A skill contains the guidance, references and templates its activity needs. When it hands work to another skill, it names that skill and its plugin and describes the handoff. If the destination is not installed, the skill returns the handoff for a separate session.

## Methodology

The methodology documents describe Engineering as a whole, and installed skills do not read them.

| Document | Read it when |
| --- | --- |
| [Principles](docs/methodology/principles.md) | Choosing the scope of process, assigning responsibilities or setting up the methodology. |
| [Work model](docs/methodology/work-model.md) | Defining an issue, deciding how far to decompose work or recording dependencies. |
| [Domain model](docs/methodology/domain-model.md) | Allocating responsibilities, designing a contract or sizing a domain. |
| [Documentation model](docs/methodology/documentation-model.md) | Writing proposed specifications, current requirements, glossary entries or ADRs, or retrieving historical decisions. |
| [Git lifecycle](docs/methodology/git-lifecycle.md) | Establishing an execution branch, preparing a change request, integrating, accepting or closing work. |
| [Verification](docs/methodology/verification.md) | Reviewing a change, verifying an outcome or deciding whether existing evidence still applies. |

## Guides

- [Getting started](docs/guides/getting-started.md) walks through setup and an initial change.
- [Choosing a workflow](docs/guides/choosing-a-workflow.md) covers entry points, shortcuts and session boundaries.
- [Architecture and requirements](docs/guides/architecture-and-requirements.md) explains domains, contracts and canonical records.
- [Parallel delivery](docs/guides/parallel-delivery.md) covers decomposition, independent execution and integration.
- [Quality and acceptance](docs/guides/quality-and-acceptance.md) explains how review, verification and acceptance use evidence.
- [Worked workflows](docs/guides/examples.md) illustrate a defect, a substantial enhancement, a migration and an uncertain initiative. The [small defect](docs/examples/small-defect.md), [cross-domain delivery](docs/examples/cross-domain.md) and [domain, contract and ADR](docs/examples/domain-contract-adr.md) examples show completed records.
- The [product specification](docs/product.md) states the intent, workflows and skill map.

## Contribute and release

Edit skills in place under `plugins/<plugin>/skills/<skill>/`. Keep every link inside the skill directory. Templates that several skills produce are copied into each producing skill's `assets/`. The tests fail if the copies differ.

```sh
python3 -B -m unittest discover -s tests/engineering -v
```

Opt-in host checks install the plugins with temporary configurations:

| Variable | Checks |
| --- | --- |
| `ENGINEERING_TEST_CLAUDE=1` | Claude Code installation of each plugin and the bundle, and the upgrade from 0.6.0 |
| `ENGINEERING_TEST_CODEX=1` | Codex installation and skill discovery for each specialist |
| `ENGINEERING_TEST_SKILLS=1` | Single-skill installation with the skills installer, and OpenCode discovery |
| `ENGINEERING_TEST_GITHUB=1` | Claude Code installation from GitHub, pinned to a tag and tracking `main` |

To release, set the same `version` in each plugin's `plugin.json`, its `.claude-plugin/plugin.json` and the marketplace metadata. Claude Code and Codex refresh installed copies only when the version changes. Add the release to [HISTORY.md](HISTORY.md), merge to `main`, tag the merge commit `vX.Y.Z` and publish a GitHub release from the tag.

## Licence

The [MIT licence](LICENSE) covers original Engineering material. Engineering retains the [upstream MIT notice](LICENSE-AI-HERO) for material derived from AI Hero. See the [source provenance](UPSTREAM.md). Each skill includes both notices in its `LICENSE.txt`.
