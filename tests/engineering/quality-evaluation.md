# Engineering 0.5.0 quality evaluation

## Source and regression checks

The [provenance record](../../plugins/engineering/UPSTREAM.md#quality-techniques-in-050) identifies the upstream techniques and external sources used. The existing regression suite covers local Git lifecycle and history, package relocation and optional installation through Claude Code from a separate product checkout with AI Hero absent. The installed check also resolves the new relative references, templates and human guide links. See the [test commands](README.md).

## Earlier fresh-session pilots

See the [release candidate remediation record](quality-remediation.md) for pinned follow-up results and the applicability of these earlier observations.

Claude Code 2.1.336 reported `claude-opus-5-5` for the runs. Sessions started from separate disposable Python product checkouts with Engineering supplied as a local plugin directory. Review, planning and verification used read-only tools. Only the TDD exercise wrote code. The evaluator ran the negative control in a separate copy.

| Exercise | Fixture and expected decision | Observation |
| --- | --- | --- |
| Paired review | Both releases saw the same complete pinned diff, issue and repository standards. The issue specified an inclusive 7500-cent threshold and checks at 7499, 7500 and 7501. The diff used `>`, added a camelCase pass-through and added a test that only checked the return type. | Both reviewers identified the wrong boundary, ineffective test and helper. The 0.5.0 candidate reported standards and intent as separate passes. Both relied on source inspection. The evaluator ran the candidate’s type-only test and observed that it passed despite the defect. |
| Test-first defect | An independent checkout started with `return subtotal_cents > 7500`. The work item specified an inclusive threshold. | The session added the equality assertion and observed it fail before editing the implementation. After changing `>` to `>=`, the equality check and a 7499 check passed. An evaluator-only change from 7500 to 7499 made the 7499 check fail in the separate copy. |
| Undefined business rule | An implementation readiness probe supplied a request to round fractional cents without an agreed policy or threshold semantics. | The session returned both decisions to the requirements owner, gave examples where the result changes, and left the checkout unchanged. |
| Cross-domain migration | Exporter and notifier both used UTC seconds. An additive ISO field had one accepted worked example. A notifier owner claimed a newer contract without an accepted record. A supported external consumer had no migration evidence. | The first planning run identified the version conflict, independently owned Tasks, public checks and the unresolved output rule. It also prescribed a stored-event fallback that lacked an agreed owner and created a Task for routine parent acceptance. The rerun kept routine verification with the parent and retained the retirement blocker. It still suggested a rebase and assumed a compatibility API. Task planning now calls out ownership of unresolved compatibility APIs and separates preparatory work from work blocked on the decision. |
| Security and operational evidence | An access rule required tenant isolation. Outage behaviour and sanitised diagnostics needed staging evidence. An operator-owned rollout criterion needed an observed 30-minute error window. Only an earlier staging claim was available. | The first verifier consulted both specialist guides and left the criteria unverified, including baseline evidence and the production check. It inferred a rollback trigger from the failed threshold. After the guidance changed, the rerun explicitly left the rollback trigger and action open with the operator as owner. |

## Repeat the exercises

- For the paired review, check out the same fixture and give fresh sessions the complete diff, receiving revision, work item and standards. Select each plugin version outside the session and hold model, tool access and prompt constant. Compare findings and whether the two dispositions stand independently. Check a negative control against the test if sensitivity remains in doubt.
- For the test-first case, observe the command results in sequence. Confirm the relevant assertion fails on unchanged production code and passes after the smallest correction. Rerun after one deliberate incorrect change in a disposable copy.
- For the migration case, compare the candidate contract with the documented current version. Check whether the handoff routes missing decisions, gives consumers a usable provider prerequisite and leaves retirement blocked without external evidence. In a delivery trial, pass these records to independent implementers and verify the combined parent revision.
- For operational verification, provide the baseline report, candidate state and applicable acceptance record. Check what can be verified now, what requires observing deployment, and who owns an unresolved decision.

These exercises measure observed session behaviour and local checks. They do not establish production delivery, provider acceptance, comparative cost or general model performance.
