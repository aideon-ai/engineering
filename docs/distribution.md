# Engineering marketplace distribution

Keep seven specialist plugins and one complete bundle. Each specialist should perform its own activities with a local copy of the guidance it uses. A workflow can recommend a skill from another plugin and hand off the artefact that skill needs.

This audit covers the 0.5.0 marketplace at `b978427`. The split targets 0.6.0.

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

## Cross-plugin reads

The audit resolved relative Markdown links from the 28 skills, their supporting files, the six methodology references and the templates. Classify each cross-plugin link by what the activity does with it.

| Consumer | Material it reads | Package treatment |
| --- | --- | --- |
| Design and Planning | Test seam selection in `tdd/TEST-DESIGN.md` | Include the test design guide. |
| Assurance | Test quality in `tdd/TEST-DESIGN.md` | Include the same guide. |
| Assurance | Security and operations guidance from `design-domains` | Include both specialist guides. |
| Discovery | Domain language guidance in `design-domains/SKILL.md` | Put the procedure in a support file that Design and Discovery can include. |
| Any package that includes the documentation model | The decision map structure in `wayfinder/SKILL.md` | Put the map and decision record structures in a support file. Keep the `wayfinder` procedure in Discovery. |

Include specialist material as ordinary Markdown outside skill discovery directories when the package excludes the skill that defines it. Retain anchors and conditional loading. Keep the six methodology references and shared templates in their existing canonical locations. Release packaging can copy reference and template files and rewrite links within each package.

## Workflow hand-offs

Cross-plugin skill calls are transitions between activities. A hand-off identifies the destination and records the relevant work item, proposal, change request or evidence. Where the host cannot invoke the destination, return the hand-off for a session with that plugin installed.

| Source | Transitions |
| --- | --- |
| Core | The guide and intake recommend activities across the marketplace. Triage can hand off clarification to Discovery or acceptance to Assurance. |
| Discovery | Diagnosis hands repository changes to Delivery. Prototypes can feed Design or Delivery. Clarification and decision mapping can hand findings to Design or Improvement. |
| Design | Architecture improvement can hand an unresolved decision to Discovery. |
| Planning | Feature and Task planning hand unresolved boundaries or contracts to Design. |
| Delivery | The `implement` skill refers evidence-only work to Assurance. The manager sends review, verification and acceptance requests to Assurance. Test-driven development can refer an unresolved public interface to Design. |
| Assurance and Improvement | The activities can run with local guidance and project artefacts. Review, verification and integration belong to the same plugin. |

A manager using Delivery alone can assign code changes and record a review hand-off. An Assurance session can use that record to review, verify and accept the change. The manager resumes from the resulting revision and acceptance record.

## Package and upgrade

Use one checked-in map of skill names to plugins. Use it to generate the marketplace entries, release packages and site catalogue. Edit canonical material in the repository and generate the files used for distribution. Validate their link targets and anchors from an unrelated checkout. Preserve required notices in every package that contains upstream material.

Use the same version for the specialist plugins and bundle. Pin the bundle dependencies to that release. The installation command stays `claude plugin install engineering@aideon-engineering`. Claude Code prefixes each skill command with its plugin name. After the split, `/engineering:verify` becomes `/engineering-assurance:verify`. Publish the command map with the upgrade instructions. The proposed bundle contains no skill aliases or additional skill copies. [Claude Code plugin dependencies](https://code.claude.com/docs/en/plugins/dependencies) · [Plugin manifest reference](https://code.claude.com/docs/en/plugins/manifest-reference)

Claude Code 2.1.336 validated two fixture packages. The bundle installation added its exact-version Assurance dependency. Installing Assurance separately added only Assurance. Each installation used temporary settings and a separate product directory. In a second fixture, the command line upgraded a skill-bearing 0.5.0 package to a 0.6.0 bundle. The upgraded bundle contained zero skills, and Claude Code installed Assurance with the moved skill. Skill discovery after reloading a running session remains unverified.

## Release checks

1. Compare the 28 packaged skills with the source inventory. Expect one executable copy of each skill in the full installation.
2. Install each specialist with a fresh configuration and the marketplace source absent during discovery. Expect only its skills and local support files.
3. Install the complete bundle in a fresh configuration. Expect all seven specialists at the bundle version.
4. Upgrade an existing 0.5.0 installation. Reload the plugins and confirm that the new commands replace the old commands.
5. Run a standalone Assurance session and a Delivery-to-Assurance hand-off in a separate product checkout. Keep AI Hero absent. Verify that the receiving session can resolve the artefacts and apply current evidence.
6. Rerun the existing regression checks. Review new documentation and site text with Vale and LanguageTool before pushing.
