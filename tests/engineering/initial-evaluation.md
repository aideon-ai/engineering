# Initial evaluation

The pilot used Claude Code 2.1.336 and a disposable Python product with Returns and Receipts domains. The Engineering sessions exposed no AI Hero skills. They read the selected skill and linked references from the relocated package. The installed-cache check used a separate clean Claude configuration.

## Results

| Check | Observation |
| --- | --- |
| Package and local Git | All three automated checks passed. Claude Code installed Engineering as the only non-built-in plugin from a separate checkout. After removal of the staging source, Haiku loaded all eleven installed skill entry points and read Intake and its two referenced documents from the cache to classify a defect. The Git fixture exercised progressive merges, failed parent verification, tracked remediation and historical retrieval after branch deletion. |
| Planning handoff | Sonnet 5.5 produced a Feature handoff, two domain Tasks and a system-check Task. It named the shared contract, declared child targets and parent receiving branch. The fixture owner confirmed assumptions about compatibility, input validation and error types. |
| Concurrent implementation | Two fresh Haiku 5.5 sessions implemented from that handoff in separate issue worktrees. The Returns suite passed 17 tests and Receipts passed four. Each changed its domain README. Both added a shared package marker for test discovery. |
| Independent review | The first session could read source files but could not obtain the diff and reported an incomplete review. A fresh session received the full patch and revisions, found the shared file outside Returns scope, and requested revision-specific checks before acceptance. Both sessions left the worktree clean. |
| Independent verification | A fresh Sonnet 5.5 session checked the merged candidate and reported five of six parent criteria met with the examined SHA. It kept the persistent system-test criterion open despite reproducing the desired behaviour in a disposable check. It left the candidate clean. |
| Small changes | Intake routed a negative-refund defect and a display-format enhancement to separate standalone Tasks. Each had local evidence and a short implementation and verification path. |
| AI Hero comparison | The same Sonnet model applied AI Hero 1.3.2 `to-tickets` to the same baseline and proposed the same two domain changes and one system check. It explicitly raised the tension between its vertical-slice guidance and the requested independence. Engineering additionally proposed the contract and declared where changes would merge and the parent outcome would be verified. |

The pilot exposed two ambiguities. Both implementers added the same shared package marker, so planning now assigns shared prerequisites one owner and implementation checks every new path against scope. The plan also mixed a persistent system-test Task with an evidence-only alternative, so Task handoffs now specify which kind they produce.

The model trials used local worktrees, PR-ready handoffs and a local candidate merge. No hosted GitHub review, merge or issue closure was exercised. The trials are representative runs, with no reliability or performance claims.
