# Engineering 0.6.0 distribution evaluation

The checks exercised distribution commit `5beda5690b21e3ef20473d7f868d281fdec8580b`, whose generated `dist/plugins` tree is `f26042b23f1540b625f0cf0ffb096804142cd44f`. Run the [automated checks](README.md#run-the-package-and-lifecycle-checks) to reproduce the local installation and upgrade.

## Installation and upgrade

Claude Code 2.1.336 installed each of the seven specialists separately in disposable homes. It also installed the complete bundle from a separate product checkout and reported 28 distinct Engineering commands. Installation checks removed the staged marketplace and checked that the installed files remained available.

The upgrade started with the 0.5.0 monolith. A running Claude Code session discovered the original commands. A separate process updated the marketplace and plugin. After the running session reloaded plugins, all 28 commands resolved under the seven new namespaces. The session reported zero commands under the original namespace.

## Isolated skill sessions

Each case used a fresh Claude Code 2.1.336 session with Claude Opus 5.5. The evaluator copied only the package under test outside the source repository and supplied it through `--plugin-dir` and `--add-dir`. The runs disabled user, project and local settings and MCP servers. The session had read, search and skill tools. It could neither edit the fixture nor execute shell commands. AI Hero was absent.

| Package | Fixture and prompt | Observed outcome |
| --- | --- | --- |
| Core | An unclear cross-domain change needed clarification. Discovery was absent. | Recommended repository-grounded clarification and identified the next command and an alternative. |
| Discovery | Decide whether export defaults to local time or UTC. Design was absent. | Used the installed decision-record guidance and left a decision to resolve before specification. |
| Design | Design a Reports interface with a database dependency. | Loaded the packaged test guidance and proposed an independently testable public boundary. |
| Planning | Checkout and Billing needed one shared test configuration change. A retry policy remained unresolved. | Assigned the shared prerequisite one owner and held affected work pending the policy decision. |
| Delivery | Confirm rounding on a pinned revision. Assurance was absent. | Produced an evidence-only handoff with a revision, command and criterion. |
| Assurance | Two checks had passed at an older candidate revision. | Identified stale evidence and withheld both criterion verdicts. |
| Improvement | A shared-file collision delayed a parent outcome. | Recommended a single owner for shared prerequisites, with evidence and a specific follow-up check. |

## Handoff and complete installation

A separate Delivery session handed a rounding check to a fresh session with only Assurance installed. The evaluator ran `python3 -B -m unittest -v` at fixture revision `55fb99a5ab849eab69b841fc58ef000f7e7bc7d8`. One test passed. The verifier judged that the supplied result supported the narrow rounding criterion and requested more command output to establish the revision and working-tree state independently. The exercise made no product changes and accepted no work item.

The complete installation exposed the bundle and all seven specialists. Core found the installed Design instructions, used them to recommend a cross-domain contract handoff and supplied the next command.

The model sessions assessed representative skill behaviour under constrained local conditions. The automated tests assessed local installation and reload. Neither exercised hosted marketplace updates or measured production delivery effectiveness.
