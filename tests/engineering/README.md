# Engineering evaluation

## Run the package and lifecycle checks

Run from the marketplace checkout.

```sh
python3 -B -m unittest discover -s tests/engineering -v
ENGINEERING_TEST_CLAUDE=1 python3 -B -m unittest discover -s tests/engineering -v
python3 scripts/check_versions.py --base origin/main --strict
```

The first run checks the relocated package, the eleven skill entry points, the six references and their relative links. It exercises concurrent child worktrees, base advancement, a failed Feature check, a branch for remediation, merge through Epic to `main`, evidence-only verification and ADR retrieval after branch deletion. The Git fixture models merge effects locally. It uses no GitHub issues, PRs or release credentials.

The ADR fixture creates and supersedes an ADR within temporary branches. It compares merge-commit, squash and rebase integration. For squash and rebase, it checks that a fresh branch-only clone lacks the referenced SHA and a clone fetching the retained tag can recover the original file.

The opt-in test stages the local marketplace in a temporary directory, installs Engineering through Claude Code from a separate product checkout, checks that Engineering is the only non-built-in plugin, removes the staging directory and verifies the installed copy. The production marketplace continues to install from GitHub.

## Exercise the skills in fresh sessions

Use a disposable product checkout. Give each session only its issue, durable links and selected skill. Choose the models outside the plugin. For a cross-model trial, record the planning model and implementation model and preserve the planner's handoff without editing it. Use local issues and PR drafts or a disposable GitHub repository if testing real merges and closure.

| Case | Start and expected outcome |
| --- | --- |
| Small defect | Intake a reproducible fault in one domain. Expect a standalone Task with a regression test and scoped review. |
| Small enhancement | Add one bounded capability. Expect only the issue levels needed to communicate and verify it. |
| New domain | Add a capability with a distinct responsibility. Expect a design with a public contract, dependency direction and documentation linked near the code. |
| Concurrent domains | Plan a change to a provider and its consumer. Establish the contract, then hand one issue to each independent implementer. Expect domain-bounded changes and checks that can run before parent integration. |
| Independent assurance | Give fresh reviewers and verifiers the issue, contracts and PR revision. Expect actionable code findings and a criterion-by-criterion behavioural verdict without edits. Advance the base and confirm that affected evidence must be refreshed. |
| Failed parent integration | Accept child changes, then fail a parent-only check. Expect a recorded failed revision, a targeted remediation Task from the parent, and verification after its merge before the parent PR advances. |
| Requirements and history | Amend a requirement in place, retire another if relevant, and replace a superseded ADR. Expect current docs to match the accepted state and the retired ADR to be retrievable from a retained revision after branch removal. |
| Evidence-only | Verify a named revision without editing. Expect recorded evidence and issue acceptance without a commit or PR. |
| Technical migration | Change an interface consumers already use. Expect compatibility or a migration sequence, explicit blockers, and rechecking affected work when the contract changes. |

For the concurrent case, a simple fixture is an existing Returns domain, a Receipts domain and an application-level composition check. Add partial refunds. The provider calculates the refund and remaining amount. The consumer formats both. A parent check exercises them together. Keep the two domain changes independently testable and have the parent verify the composed behaviour.

## Compare AI Hero

Run the same small change and concurrent case with the equivalent installed AI Hero skills in a separate checkout. Hold the request and repository state fixed. Compare how much context implementers need, whether issues fit a domain, when composition is tested, how work is accepted, and whether the results can be reproduced in independent sessions.

Record model and host versions, planning and implementation token use, reported cost and elapsed time for each phase. Record acceptance scope, checks, scope violations, interventions and rework against the unchanged handoff before comparing the cost per accepted outcome. The deterministic checks establish packaging and Git mechanics. Session trials establish how reliably the instructions guide an agent.

See the [initial evaluation](initial-evaluation.md) and [0.2.0 follow-up](follow-up-evaluation.md) for observed outcomes and changes to the instructions.
