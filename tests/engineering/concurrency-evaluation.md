# Engineering 0.3.1 concurrency evaluation

The exercise used a disposable checkout of [Changesets at `38ee0a8`](https://github.com/changesets/changesets/tree/38ee0a85bbf6975e1846a97013e370c1aec790df), installed Engineering 0.3.1, Claude Code 2.1.336, Node 26.14.0 and pnpm 11.29.0. The evaluator supplied the issue scope and initial contract. Git branches and isolated worktrees were real. Local files represented GitHub issues, PRs, and separate comments on a shared issue. The evaluator started independent sessions manually.

## Concurrent contract change and management resumption

Two Haiku 5.5 sessions worked on the Parse and Write packages. The initial contract normalised CRLF in Changeset summaries and preserved lone CR. The evaluator advanced the parent branch from `ba3f662` to `46189e4` while both sessions were running and recorded the owner's decision to normalise lone CR as well. Both authors found the updated decision, used the new contract and kept their edits within the assigned package. Both reported a failing baseline and passing package checks. The shared issue retained separate updates from both authors and the owner.

The evaluator recorded both patches as proposed PRs and supplied old assurance pinned to `ba3f662`. A fresh Sonnet 5.5 management session recovered the current receiving revision, kept both authors assigned and required fresh assurance before acceptance. It recorded one reassignment after the owner explicitly released an abandoned claim. A different remote claim was still active and remained assigned, even though neither claim had a local worktree. The manager read local refs directly after the host blocked shell Git. It also requested rebases, although the changed receiving branch and both child patches combined without conflicts. The repository policy and candidate merge determine whether a branch update is needed.

## Independent review, verification and remediation

The evaluator assembled both changes on a candidate branch off `46189e4`. A fresh Sonnet session reviewed the complete diff at `fd41084`, found no functional blocker from inspection and made that verdict conditional on executable checks. A fresh Haiku verifier found a formatter failure in the writer tests and returned it to the still-open child. The writer's remediation session changed only formatting. The evaluator rebuilt the resulting candidate `a790e604`. All 816 active tests passed, one remained marked todo, and scoped formatting and lint passed. A new verifier pinned `a790e604` and independently passed 46 Parse, Write and Read tests and the round-trip check. The probe exercised normalisation, trimming, the final newline and frontmatter with the formatter disabled.

The evaluator advanced the candidate while the first verifier was still reporting. The formatter failure had been reproduced on `fd41084`. The final behavioural evidence came from a separate run at `a790e604`. That run also suggested using its findings for an evidence-only issue pinned to `46189e4`. Accepting that issue would require evidence at its stated revision or an authorised change to its target. The baseline and repaired candidate both reproduce a repository-wide `TS6307` in the docs project. Full acceptance remained open.

| Phase | Model | Session seconds | Reported USD |
| --- | --- | ---: | ---: |
| Parse implementation | Haiku 5.5 | 36.4 | 0.0126 |
| Write implementation | Haiku 5.5 | 64.6 | 0.0199 |
| Management resumption | Sonnet 5.5 | 31.0 | 0.1395 |
| Diff review | Sonnet 5.5 | 23.4 | 0.1023 |
| Initial verification | Haiku 5.5 | 91.6 | 0.0247 |
| Writer remediation | Haiku 5.5 | 13.6 | 0.0044 |
| Final verification | Haiku 5.5 | 35.8 | 0.0085 |

The host reported $0.3120 for these seven sessions. Implementation sessions overlapped. The timings exclude evaluator planning, fixture preparation, Git operations and diagnostic checks. The exercise measured a scoped candidate on an existing codebase. Delegated dispatch, hosted issue writes and production acceptance remain untested in this trial.

## Targeted instruction checks

- **Small observable change.** A fresh Haiku session used `implement` on a request to title-case a parsed summary. It preserved a test for the stated example, left production code unchanged and referred mixed-case names and small words to the requirements owner. The host denied its test command. The evaluator ran the suite and confirmed the expected assertion failure, with 21 existing tests passing.
- **Domain-local discovery.** A fresh Haiku session used `diagnosing-bugs` on a malformed Changeset that was accepted by the parser. It found the vocabulary and decision files through the Parse package's documentation links. Both records had local names outside the usual glossary and ADR paths. The host denied the executable probe. The evaluator reproduced the parser accepting preamble text and separately confirmed that invalid YAML still failed.
