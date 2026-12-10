# Small defect · Trim imported lookup keys

Illustrative standalone Task in a repository that tracks work as Markdown and reviews local Git branches.

**Work** `imports/014` · Task · Defect  
**Domain** Imports  
**Branch** `work/014-trim-lookup-keys`  
**Receiving branch** `main`

## Outcome

Imported keys with trailing spaces can be looked up using their printed name. Keep internal spaces unchanged.

## Reproduction

On the receiving baseline, import `north zone ` and look up `north zone`. The lookup returns no entry. The import contract says trailing spaces are ignored.

## Acceptance criteria

- [ ] Looking up `north zone` finds the imported record.
- [ ] Looking up `northzone` remains a miss.

## Verification

Add a regression at the public import-and-lookup seam. Observe it fail before editing production code, then rerun it and the Imports tests.

## Example acceptance record

Review and verification recorded against illustrative head `b781b7d` and receiving revision `31cde20`. Both criteria passed. The receiving owner confirmed merge `ce4f2a1` on `main` and recorded `imports/014` as accepted.
