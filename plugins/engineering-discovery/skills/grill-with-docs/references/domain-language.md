# Domain language

Read the nearest domain glossary and any map to adjacent contexts. Challenge disagreements between the glossary, user and code as they arise. Use concrete scenarios, including exceptions, to test whether two words are synonyms or denote distinct concepts. Choose a precise term within each context and make translations explicit at the boundary. Record agreed terms and unresolved meanings in the proposal as they arise. Use the [glossary entry structure](#glossary-entry) for agreed terms. Write short glossary definitions that link related terms and leave out implementation detail.

## Glossary entry

```markdown
| Term | Meaning |
| --- | --- |
| <Term> | <Concise definition in this domain> |
```

Term and meaning are essential. Link the applicable bounded context glossary. Include a context qualifier, boundary translation or alias where a reader might otherwise use the term incorrectly.
