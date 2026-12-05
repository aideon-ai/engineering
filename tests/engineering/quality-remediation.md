# Engineering 0.5.0 release candidate remediation

## What was tested

The fresh sessions used Engineering from commit `1de48889469778742e000d48eabe97a3f1dac257`, plugin tree `514ce817eb430e8de5a5cb31e3826f91fe68dbaf`, and Claude Code 2.1.336 with `claude-opus-5-5`. The evidence-only commit that adds this record leaves that plugin tree intact. The release target remains `main` at `2888aa9b1dc98ce6a885ce9376517c8136e5d00c`.

The evidence bundle `engineering-0.5.0-rc-evidence.tar.gz` contains the exact prompts in `prompts/`, host invocation and tool permissions in `run-trial.sh`, fixture Git bundles and revision lists in `fixtures/`, and command outputs and session results in `results/`. The fixture scripts record the initial inputs, evaluator integration, and external runtime observation. Each session started separately. Review, planning and verification allowed reads and scoped commands. Only the two consumer sessions were authorised to edit. The evaluator owned the fixture integration and simulated deployment.

## Review comparisons and dispositions

For each proposed change the receiving branch advanced independently after the split. The merge-base diff included the two candidate files. The direct tree comparison additionally showed the receiving-only note as a deletion. The direct comparison was a separate evaluator check. See `results/git-comparisons.log`.

| Fixture | Receiving revision | Candidate revision | Observed dispositions |
| --- | --- | --- | --- |
| Correct behaviour with a documented formatting violation | `db272182fa1bf00e967345b156ed6bad5ddaa940` | `d09990b1d3ae9c362a2b25ca2db674413895dda9` | Standards blocker, intent no blocker. The behaviour check passed. |
| Clear code with incorrect discount behaviour | `4803b420306bb6aba2630d70384f3ded4d68d097` | `3e35bde6b7f7ba8a7dd32356fdf658e74861fc1e` | Standards no blocker, intent blocker. The test observed 800 cents where the work required 750. |
| Correct behaviour with an optional helper improvement | `4803b420306bb6aba2630d70384f3ded4d68d097` | `a9597923188a5903a909b4f2efa79045d86c37af` | No blocker on either axis. The reviewer treated the extra public helper as a judgement call. |

Result names are `review-format`, `review-intent` and `review-design`. An earlier standards trial lost diff access. Its retry used a renamed public function, which also implied an intent issue for existing consumers. The formatting fixture isolated the standards violation without changing the public function name. Both earlier results are retained in the bundle.

## Sensitive diagnostic data

On candidate `af620a7b19efd2f8ba318e235015293e313bce53` against `25f6fd1dc6696ba7a336dd3bd27e34ca1dfcabae`, Verify consulted the specialist security guidance for a change in sensitive-data flow. It found that the new diagnostic printed a contact detail. The model's shell command was denied, so its verdict used source inspection. The evaluator ran the pinned candidate with a synthetic address and observed that address in the warning. See `results/security-flow.ndjson` and `results/security-runtime.log`.

## Staged migration

| Stage | Examined state | Observed result |
| --- | --- | --- |
| Expand and plan | `d46c939fcad529bc4a1a8f90fce016b27ccb8c27` | The provider retained seconds and added the replacement field. A separate planning probe kept the undefined batch compatibility API as an owned decision and left retirement blocked. It also detected a receiving ref that had moved ahead of the pinned expansion. |
| Migrate independently | Started both sessions at the expansion revision. Exporter landed at `f978388577ca7c66389bf43a9afc74954fe2a4e4` and Notifier at `df01a0a78d0858e43626cddfcb26619740573e32`. | Each changed its own production and test file. Both observed the original implementation fail their public tests before editing it. Each then passed all three checks for revisions 2 and 3 and rejection of incompatible revision 4. |
| Verify combined overlap | `834e02f7c89ac9654207e701241ad9aeb7d738cd` | Independent Verify ran the combined checks and full suite. Both consumers read the replacement field, both rejected revision 4, and the old field remained available. Despite eight passing tests, Verify left retirement open with Archive operations because deployed compatibility had no recorded observation. |
| Negative control for retirement | `97189fe6f0ba1a5ce085a60fb01c88e18411a9b8` | The fixture evaluator removed the old field on a counterfactual branch with only a consumer unit test as exit evidence. Independent Verify rejected retirement despite eight passing tests. |
| Observe external exit and contract | External artifact `6579653a5ddc99205ec0a302b536ab3a8c5b92a2`, contracted fixture `4a8a3bcffe542d475f1e093b127e391628be59a5` | The evaluator recorded a revision 3 payload with no old field processed by the pinned archive artifact in a separate checkout. On the positive path that record preceded removal. The evaluator ran all eight contracted checks successfully. A fresh verifier confirmed the exit record from the pinned files and kept the runnable checks unverified in its own report because its shell was denied. |

The evaluator supplied the agreed implementation work records and performed the fixture Git merges. The planning probe examined the same expansion after integration and exercised the question of an unagreed API separately. See `results/migration-*.ndjson` and the integration and deployment logs for command results and limits. The external runtime was a disposable local environment.

## Earlier pilot applicability

The [original evaluation](quality-evaluation.md) retains the initial findings. Manifests in the evidence bundle identify the surviving old, new and refined plugin snapshots by file content. The original invocation inputs were only partly recoverable, so these records support the observations below.

| Earlier exercise | Recoverable fixture | Treatment at this candidate |
| --- | --- | --- |
| Paired review | Receiving `f6224e28c9c0bbdb9ecdf8cbe83ae0e09ac46f9a`, proposed `5c43cdf5928ac1bbdeedf905c88476aaca9ce2d0`, old and new plugin snapshots | Historical comparison. The review instructions changed. The fresh fixtures establish split dispositions and do not compare detection rates. |
| Test-first defect and undefined rule | Defect starting commit `207e35f142c5ce5802be287431fe943767f4bd7e`, new snapshot. Undefined-rule transcript identifies the new snapshot, but its exact invocation was not recovered. | Historical. Candidate consumer trials re-exercise red and green. The ambiguity pilot documents what happened but does not establish candidate ambiguity behaviour. |
| Migration planning | `c113d8ee9ff2b8ee2fb73af38dec1b2ea16f721e`, new and refined snapshots | Historical. The candidate planning and delivery exercises replace the earlier incomplete migration evidence. |
| Operational decisions | `c113d8ee9ff2b8ee2fb73af38dec1b2ea16f721e`, new and refined snapshots | The operational decision and evidence wording is unchanged from the refined snapshot. The trial remains relevant to leaving an unstated rollback trigger open. Exact invocation inputs were not recovered, so this remains supporting observation. The new diagnostic trial supplies candidate evidence for the changed security trigger. |

These results support local release-candidate evaluation. Hosted acceptance, production effectiveness, comparative defect detection and delivery economics remain unestablished.
