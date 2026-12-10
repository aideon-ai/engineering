# Engineering release history

Engineering began by adapting [AI Hero](UPSTREAM.md) to domain-oriented development in monorepos. It retains upstream techniques for questioning, investigation, design and implementation. It adds persistent work records, domain-bounded Tasks, independent assurance and recursive integration.

| Release | What changed | Imported commit |
| --- | --- | --- |
| 0.1.0 | Established domain decomposition, progressive planning and recursive integration. | `fb56e58` |
| 0.2.0 | Added concrete domain and requirements reasoning and exercised hosted acceptance. | `107d58e` |
| 0.3.0 | Restored standalone investigation, implementation and coordination techniques from AI Hero. | `9952d99` |
| 0.3.1 | Exercised changing contracts, stale evidence and ownership across concurrent sessions. | `94b9eed` |
| 0.4.0 | Established reusable artefact templates and provider-independent repository configuration. | `63175bd` |
| 0.5.0 | Strengthened review, test design, requirements, migration and architecture guidance. Independently exercised the release corrections in local fixtures. | `9a897fe` |

| Release | What changed | Tag |
| --- | --- | --- |
| 0.6.0 | Divided the skills into seven specialist plugins and a bundle that installs them. | `v0.6.0` |
| 0.7.0 | Made the plugin directories the maintained source and each skill self-contained. Added Codex and Agent Plugins metadata, and removed the generated distribution tree. Commands are unchanged from 0.6.0. | `v0.7.0` |
| 0.7.1 | Moved work classification out of the issue body. Level, nature, area and shared-resource lanes are labels, and parents and blockers use the tracker's native links. Setup seeds the labels and issue templates. Commands are unchanged from 0.7.0. | `v0.7.1` |
| 0.7.2 | Planning blocks a Task or requirement on any open decision, and links the decision record without copying its proposed value. A planned Task records the command that found every path, symbol, field and requirement ID it uses. The category label may be a repository category in place of a nature label. Agents read tracker guidance from the default branch. Commands are unchanged from 0.7.1. | `v0.7.2` |
| 0.7.3 | Agents no longer settle design questions alone. `specify` and `design-domains` record each unsettled choice and unconfirmed assumption as an open decision with a recommendation, and send it to grilling. Planning blocks work on it, triage does not mark blocked work `ready-for-agent`, `implement` does not start it, and `code-review` reports a change that settles one. Commands are unchanged from 0.7.2. | `v0.7.3` |
| 0.7.4 | `define-stories` checks a new requirement identifier against those already in use or proposed, and checks what a Story says about the code before publishing. `plan-tasks` records prerequisites as native blocking links, and a separate session reviews Tasks planned in parallel. User-facing text is an open decision until its owner confirms it. Setup records the command that lists requirement identifiers. Commands are unchanged from 0.7.3. | `v0.7.4` |
| 0.7.5 | Rewrote skill and documentation wording that the toolkit's AI-tell checks flagged, such as Oxford commas, semicolons, vague vocabulary and figurative verbs. The rules and their meaning are unchanged. Commands are unchanged from 0.7.4. | `v0.7.5` |
| 0.7.6 | Every work item that changes the repository has its own branch, at every level. Each item records its exact **Branch** and its parent's **Branch** as its **Receiving branch**, and agents use those fields as written. Review and acceptance block a change request that targets any other branch. A parent's combined verification runs once its required children are accepted, and an unfinished parent no longer counts as a failure. Commands are unchanged from 0.7.5. | `v0.7.6` |

The standalone marketplace imports the Engineering plugin and selected evaluation history from its original development repository. Git path filtering preserved the order, authorship and content of the relevant changes while producing new commit IDs. Evaluation records that identify private hosted fixtures remain in the original repository. The [0.5.0 remediation record](tests/engineering/quality-remediation.md) pins the unchanged plugin tree and distinguishes fixture results from production evidence.
