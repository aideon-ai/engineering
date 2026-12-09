# Current documentation

The repository at a named revision contains the current requirements, architecture, contracts, code and tests. Documentation changes go in the same change and become authoritative on the receiving branch after acceptance and merge.

- Find the applicable records from the issue's links and the repository's guidance or documentation map: glossary, requirements, public contracts and ADRs for the affected domain. Where a record is missing, inspect the code and tests for observed behaviour and flag uncertainty about intended behaviour.
- Update the existing canonical home of each affected requirement, contract or glossary entry. Follow useful repository conventions and avoid parallel documents.
- Keep a requirement's identifier when amending it. Retire the identifier when removing the requirement, and do not reuse it. Use the repository's identity scheme for new tracked requirements.
- Describe the resulting requirement in current docs. The issue records the change narrative.
- When the work implements a proposed specification, move accepted content to its canonical current-state home through the change request and remove obsolete development artefacts.
- Keep glossary entries for terms with defined local meanings, including familiar words used in a precise way. Use comments to explain relevant constraints or intent in the current implementation.

## Historical records

Git history holds earlier repository states and the path to historical documents. Keep superseded ADRs while their rationale still helps explain the current architecture. Before removing one, point the superseding decision or its merge record to an immutable revision and former path. Never reuse ADR identifiers.

To retrieve a retired record, choose the last revision containing the file that is reachable from retained history. Retrieve it with `git show <revision>:<path>` or a permanent commit-and-path link on the configured host. If a squash or rebase would leave the old revision outside retained history, preserve the exact revision in an agreed durable ref before removing the temporary branch. Verify reachability and file retrieval from a fresh fetch after integration and cleanup.
