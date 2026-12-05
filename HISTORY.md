# Engineering release history

Engineering began by adapting [AI Hero](plugins/engineering/UPSTREAM.md) to domain-oriented development in monorepos. It retains upstream techniques for questioning, investigation, design and implementation, and adds persistent work records, domain-bounded Tasks, independent assurance and recursive integration.

| Release | What changed | Imported commit |
| --- | --- | --- |
| 0.1.0 | Established domain decomposition, progressive planning and recursive integration. | `fb56e58` |
| 0.2.0 | Added concrete domain and requirements reasoning and exercised hosted acceptance. | `107d58e` |
| 0.3.0 | Restored standalone investigation, implementation and coordination techniques from AI Hero. | `9952d99` |
| 0.3.1 | Exercised changing contracts, stale evidence and ownership across concurrent sessions. | `94b9eed` |
| 0.4.0 | Established reusable artefact templates and provider-independent repository configuration. | `63175bd` |
| 0.5.0 | Strengthened review, test design, requirements, migration and architecture guidance. Independently exercised the release corrections in local fixtures. | `9a897fe` |

The standalone marketplace imports the Engineering plugin and selected evaluation history from its original development repository. Git path filtering preserved the order, authorship and content of the relevant changes while producing new commit IDs. Evaluation records that identify private hosted fixtures remain in the original repository. The [0.5.0 remediation record](tests/engineering/quality-remediation.md) pins the unchanged plugin tree and distinguishes fixture results from production evidence.
