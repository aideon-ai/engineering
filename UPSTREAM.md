# AI Hero provenance

Engineering incorporates Matt Pocock's [AI Hero skills 1.3.2](https://github.com/mattpocock/skills/tree/e4d08bbd9e963d9c2ffabefe892a6b2e7f3d1ed1), pinned to commit `e4d08bbd9e963d9c2ffabefe892a6b2e7f3d1ed1`. The [pinned release manifest](https://github.com/mattpocock/skills/blob/e4d08bbd9e963d9c2ffabefe892a6b2e7f3d1ed1/.claude-plugin/plugin.json) defines the 27-skill source inventory. The [upstream MIT notice](LICENSE-AI-HERO) applies to the incorporated material.

| Upstream material | Engineering use |
| --- | --- |
| `grilling`, `grill-me`, `diagnosing-bugs`, `prototype`, `research`, `tdd`, `retro`, `handoff`, `writing-for-agents`, `to-questionnaire` | Ported with relevant local references and helpers. Adaptations cover invocation, artefact placement, authorisation and handoff. |
| `grill-with-docs`, `domain-modeling`, `codebase-design` | Repository-grounded interviewing, domain language and deep-module design. Current-state changes follow the documentation model. Deepening and alternative-design references are included in domain design. |
| `wayfinder`, `triage`, `improve-codebase-architecture` | Ported decision maps, issue disposition and architecture exploration. Adapted to existing tracker conventions, independent sessions and Engineering's records. |
| `ask-matt`, `setup-matt-pocock-skills`, `implement-spec` | Engineering-specific guidance, repository setup and workstream coordination. The guide adapts the upstream phase-boundary reference. Setup adapts the pinned inspection and preview procedure plus its GitHub, GitLab, Markdown, triage and domain seeds. |
| `to-spec`, `to-tickets`, `implement`, `code-review`, `pr` | Engineering adapts the upstream specification and ticket shapes, and the before-and-after evidence and merge-risk guidance from `pr`. The upstream `pr` skill credits Dex Horthy and [Humanlayer’s show-me skill](https://github.com/humanlayer/skills/blob/main/plugins/show-me/skills/show-me/SKILL.md). |
| `wizard`, `wait-what` | Deferred. Operational provisioning and optional conversation recovery remain available upstream. |
| `teach` | Excluded. Its learning workflow is outside the plugin's engineering purpose. |

## Quality techniques in 0.5.0

The [pinned review skill](https://github.com/mattpocock/skills/blob/e4d08bbd9e963d9c2ffabefe892a6b2e7f3d1ed1/skills/engineering/code-review/SKILL.md) supplies intent and standards discovery, separate pass results and the twelve named design heuristics drawn from Martin Fowler’s *Refactoring*. Engineering adapts these to configured review tools and preserves independent verification and receiving-owner acceptance.

The [post-pin comparison](https://github.com/mattpocock/skills/compare/e4d08bbd9e963d9c2ffabefe892a6b2e7f3d1ed1...72188b29f453b07d5759c56e303e1542cb1cea92) informed these targeted changes. The MIT notice also applies to adaptations from this range.

| Upstream commits | Engineering disposition |
| --- | --- |
| `f56eded` | [Implementation](plugins/engineering-delivery/skills/implement/SKILL.md) reads the linked originating proposal. |
| `3de4df8`, `64dedfb`, `5da0a43` | The [domain model](docs/methodology/domain-model.md#module-design-vocabulary) and [setup seed](plugins/engineering-core/skills/setup-engineering/assets/domain.md) distinguish bounded contexts and put glossary navigation at the relevant boundary. |
| `328fd0e`, `e007eb3` | [Prototype](plugins/engineering-discovery/skills/prototype/SKILL.md) explicitly loads the relevant procedure. [Wayfinder](plugins/engineering-discovery/skills/wayfinder/references/DECISION-RECORDS.md#tickets) links the question and observed result and delegates the experimental procedure to Prototype. |
| `bc50b96` | The [Git lifecycle](docs/methodology/git-lifecycle.md#submit-accept-and-close) tells the author to refresh the change description and evidence after revision changes. |
| `b6bfc4e`, `72188b2` | Existing Engineering scope for retrospectives and the existing interview procedure remain in use. The later grilling change concerns pausing while upstream subagents explore. |

### Technical sources

Engineering describes the following techniques in its own words. The source links identify the techniques used. External source files and frameworks are outside the package.

| Guidance | Sources |
| --- | --- |
| Requirements quality, examples and traceability | [NASA Systems Engineering Handbook, Appendices C and D](https://www.nasa.gov/reference/system-engineering-handbook-appendix/), [IREB Foundation syllabus v3.3.0, §3.8](https://hub.ireb.org/media/pages/resources/cpre-foundation-level-syllabus/9c084b1cfd-1787039954/cpre_foundationlevel_syllabus_en_v.3.3.0.pdf#page=29), [Example Mapping](https://cucumber.io/blog/bdd/example-mapping-introduction/), [Spec Kit consistency analysis](https://github.com/github/spec-kit/blob/main/templates/commands/analyze.md), [OpenSpec concepts](https://github.com/Fission-AI/OpenSpec/blob/main/docs/concepts.md), [Shape Up pitch](https://basecamp.com/shapeup/1.5-chapter-06). |
| Test seams, review and findings | [Google Engineering Practices](https://google.github.io/eng-practices/review/reviewer/looking-for.html), [Conventional Comments](https://conventionalcomments.org/), [BMad TEA test design](https://github.com/bmad-code-org/bmad-method-test-architecture-enterprise/blob/main/skills/bmad-tea-test-design/checklist.md), [Pact contract testing](https://docs.pact.io/). |
| Architecture, migration and quality scenarios | [Bounded Context](https://martinfowler.com/bliki/BoundedContext.html), [Parallel Change](https://martinfowler.com/bliki/ParallelChange.html), [SEI quality scenarios](https://insights.sei.cmu.edu/documents/704/2003_005_001_14213.pdf#page=55), [SEI ATAM](https://www.sei.cmu.edu/library/the-architecture-tradeoff-analysis-method/), [arc42 quality scenarios](https://docs.arc42.org/section-10/), [C4 views](https://c4model.com/diagrams), [Fitness function-driven development](https://www.thoughtworks.com/insights/articles/fitness-function-driven-development). |
| Security, operations and documentation | [OWASP threat modelling](https://cheatsheetseries.owasp.org/cheatsheets/Threat_Modeling_Cheat_Sheet.html), [OWASP ASVS](https://asvs.owasp.org/), [Google SRE launches](https://sre.google/sre-book/reliable-product-launches/), [Google SRE service objectives](https://sre.google/workbook/implementing-slos/), [Diátaxis](https://diataxis.fr/). |
| Paired behavioural evaluation | [Superpowers skill evaluation](https://github.com/obra/superpowers/blob/main/skills/writing-skills/SKILL.md). |
