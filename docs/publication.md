# Engineering documentation site

Organise the site around engineering work. Readers should be able to choose a workflow without first learning how the plugins are packaged.

## Site content

| Section | Reader task | Source |
| --- | --- | --- |
| Home and getting started | Understand the scope, install the release and configure a repository. | Marketplace README and the getting-started guide |
| Workflows | Choose activities and session boundaries for a defect, enhancement, migration or uncertain initiative. | The workflow guide and existing worked examples |
| Methodology and practices | Understand domain boundaries, requirements, parallel delivery, quality and acceptance. | The architecture, delivery and quality guides, with links to canonical references |
| Plugins and skills | Find a skill, see its install command and identify its inputs and hand-offs. | Plugin map and skill front matter |
| Templates and examples | Copy an artefact structure and examine a completed example. | Canonical templates and worked examples |
| Evaluation | See what packaging tests, fixtures and observed sessions establish. | Published evaluation records |
| About | Trace the methodology's development, sources, attribution and contribution process. | Release history, upstream provenance and published notices |

Use the existing human guides as the source for the first publication. Update them where a site reader needs context or an example. Generate catalogue entries from the same plugin map used by the marketplace. Until the split is released, show the released 0.5.0 commands. Use the six common references as the authority for methodology rules.

## History and evidence

Use the imported release history to explain why each release changed. Attribute the AI Hero techniques and other sources through the upstream provenance record. Link evaluations to their fixture or session evidence where accessible. Distinguish observed agent behaviour, local verification and hosted operations. State that production effectiveness and comparative delivery economics have yet to be demonstrated. [Release history](../HISTORY.md) · [Upstream provenance](../plugins/engineering/UPSTREAM.md) · [Evaluation records](../tests/engineering/README.md)

The [MIT licence](../LICENSE) covers Engineering's original material. The [upstream notice](../plugins/engineering/LICENSE-AI-HERO) covers incorporated AI Hero material. Check newly included public history, examples and evaluation records for private identifiers or data before publication.

## Build and deploy

Use Astro Starlight and its built-in search. Configure `https://aideon-ai.github.io` as the site origin and `/engineering` as the base path. Set up a build on pull requests and publish the default-branch build through GitHub Pages. Keep documentation publication independent of marketplace packaging. [Astro Pages deployment guide](https://docs.astro.build/en/guides/deploy/github/) · [Starlight search guidance](https://starlight.astro.build/guides/site-search/)

1. Build from a clean checkout with fixed tool versions and a lock file.
2. Check navigation, local links and anchors under `/engineering/`. Verify that search returns a known workflow and skill.
3. Compare catalogue counts, commands and displayed version with the release it describes.
4. Check that all four worked routes identify when a reader can skip an activity and what evidence completes the work.
5. Review changed prose with Vale and LanguageTool before pushing. Read the opening sentence of each section and check the longest sentences for clarity.
6. Verify the deployed home page, installation instructions and a deep catalogue link after publication.
