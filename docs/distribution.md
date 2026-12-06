# Engineering marketplace distribution

The repository is the marketplace. Each specialist plugin is a directory under `plugins/`, and agents install the committed files. There is no build step and no generated distribution tree.

This record describes the 0.7.0 layout. Release 0.6.0 introduced the split, but generated its plugins from one source plugin into `dist/`. Release 0.7.0 makes the plugin directories the maintained source.

## Plugin boundaries

| Plugin | Skills |
| --- | --- |
| `engineering-core` | `engineering-guide`, `setup-engineering`, `intake`, `triage` |
| `engineering-discovery` | `grilling`, `grill-me`, `grill-with-docs`, `wayfinder`, `research`, `prototype`, `diagnosing-bugs`, `to-questionnaire` |
| `engineering-design` | `specify`, `design-domains`, `improve-codebase-architecture` |
| `engineering-planning` | `plan-epics`, `plan-features`, `define-stories`, `plan-tasks` |
| `engineering-delivery` | `manage-workstream`, `implement`, `tdd` |
| `engineering-assurance` | `code-review`, `verify`, `integrate` |
| `engineering-improvement` | `handoff`, `writing-for-agents`, `retro` |

The `engineering` plugin contains no skills. It is a Claude Code bundle that depends on the seven specialists.

## Independence

Each level can be installed without the others.

| Level | Requirement |
| --- | --- |
| Skill | The skill directory contains everything its instructions link to. Supporting material goes in the skill's `references/`, and templates go in its `assets/`. A copied skill directory works without its plugin. |
| Plugin | A specialist contains only its own skills. Installing it doesn't add another plugin. |
| Marketplace | The Claude Code and Codex marketplace files list the same plugin directories. |

The [methodology documents](methodology/) describe Engineering as a whole. They are repository documentation, and the site publishes them. Skills do not read them at run time. A skill states the rules its activity needs in its own instructions or references.

## Templates and records

A template is an authoring structure for the skill that produces the record. Each producing skill has a copy in its `assets/`. When several skills produce the same record, the copies must be identical, and the tests compare them.

A skill that consumes or assesses a record states the information it needs from that record. It does not need the producing skill, or that skill's template, to be installed. A consumer includes a full template only where it must create or repair the record.

## Workflow handoffs

A transition to another activity names the destination skill and its plugin. It gives the intended outcome, the inputs and the handoff record. Each transition ends with this fallback: "If the skill is unavailable, return the handoff for a separate session." Skill instructions don't contain agent-specific commands. The installation guidance and the site catalogue give the command for each agent.

| Source | Transitions |
| --- | --- |
| Core | The guide and intake recommend activities across the marketplace. Triage can hand off clarification to Discovery or acceptance to Assurance. |
| Discovery | Diagnosis hands repository changes to Delivery. Prototypes can feed Design or Delivery. Clarification and decision mapping can hand findings to Design or Improvement. |
| Design | Architecture improvement can hand an unresolved decision to Discovery. |
| Planning | Feature and Task planning hand unresolved boundaries or contracts to Design. |
| Delivery | The `implement` skill refers evidence-only work to Assurance. The manager sends review, verification and acceptance requests to Assurance. The `implement` and `tdd` skills send a contract change to the owner of the contract. |
| Assurance and Improvement | The activities run with local guidance and project records. Review, verification and integration belong to the same plugin. |

## Manifests

| File | Reader | Contents |
| --- | --- | --- |
| `.claude-plugin/marketplace.json` | Claude Code and the skills installer | The bundle and each specialist, with `./plugins/<name>` sources |
| `.agents/plugins/marketplace.json` | Codex | Each specialist, with a local source |
| `plugins/<name>/plugin.json` | Codex and other [Agent Plugins](https://agent-plugins.org/) readers | Portable plugin metadata |
| `plugins/<name>/.claude-plugin/plugin.json` | Claude Code | The same metadata, and the bundle's dependencies |

The bundle lists its dependencies without a version constraint. A version constraint makes Claude Code look up a `<plugin>--v<version>` tag over SSH, and the installation stalls where SSH access to GitHub is unavailable. The marketplace revision fixes the versions instead. Codex does not resolve plugin dependencies. Its marketplace omits the bundle.

## Versions

`main` is the accepted distribution. Development happens on branches. A tag such as `v0.7.0` marks a fixed release, and a GitHub release publishes its notes.

Each manifest contains the release version. Claude Code and Codex refresh an installed plugin only when its version changes. Every release must change the version in all manifests. Claude Code updates each installed plugin separately, so updating the bundle does not update its dependencies. A marketplace added without a ref follows `main`. A marketplace added with a tag stays on that release. To change the tag, remove the marketplace and add it again.

## Release checks

The [evaluation guide](../tests/engineering/README.md) gives the commands.

1. Check containment. Copy each skill alone and resolve every link inside it.
2. Check discovery. Expect one copy of each of the 28 skills across the specialists, and none in the bundle.
3. Install each skill alone with the skills installer, and check that OpenCode discovers it.
4. Install each specialist in Claude Code and Codex with a fresh configuration. Expect only its skills.
5. Install the bundle in Claude Code. Expect all seven specialists at the release version.
6. Upgrade a 0.6.0 installation. Expect the same commands and no duplicate skills.
7. Install from GitHub pinned to a tag, and following `main`.
8. Review new documentation and site text with Vale and LanguageTool before pushing.
