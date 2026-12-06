# Current documentation

The repository at a named revision holds the current requirements, architecture, contracts, code and tests. Documentation changes travel with the change and become authoritative on the receiving branch after acceptance and merge.

- Find the applicable records from the issue's links and the repository's guidance or documentation map: glossary, requirements, public contracts and ADRs for the affected domain. Where a record is missing, inspect the code and tests for observed behaviour and flag uncertainty about intended behaviour.
- Update the existing canonical home of each affected requirement, contract or glossary entry. Follow useful repository conventions and avoid parallel documents.
- Keep a requirement's identifier when amending it. Retire the identifier when removing the requirement, and do not reuse it. Use the repository's identity scheme for new tracked requirements.
- Describe the resulting requirement in current docs. The issue records the change narrative.
- Keep glossary entries for terms with defined local meanings. Use comments to explain relevant constraints or intent in the current implementation.
