# Engineering evaluation

## Run the package and lifecycle checks

Run from the marketplace checkout.

```sh
python3 -B -m unittest discover -s tests/engineering -v
```

The default run checks the manifests, the 28 skills and their licence notices. It copies each skill alone and resolves every link inside it. It checks that copies of a template in several producing skills are identical, and that the repository documentation links resolve.

The same run exercises concurrent child worktrees, base advancement, a failed Feature check, a branch for remediation, merge through Epic to `main`, evidence-only verification and ADR retrieval after branch deletion. The Git fixture models merge effects locally. It uses no GitHub issues, PRs or release credentials.

The ADR fixture creates and supersedes an ADR within temporary branches. It compares merge-commit, squash and rebase integration. For squash and rebase, it checks that a fresh branch-only clone lacks the referenced SHA and a clone fetching the retained tag can recover the original file.

Opt-in checks install the plugins with temporary configurations and a separate product checkout. Set a variable to run each group.

| Variable | Checks |
| --- | --- |
| `ENGINEERING_TEST_CLAUDE=1` | Claude Code installs each specialist and the bundle from a staged copy of the marketplace. Each installation contains only its skills, and the installed files remain after the test removes the copy. A 0.6.0 installation from `v0.6.0` upgrades with the same commands and no duplicate skills. |
| `ENGINEERING_TEST_CODEX=1` | Codex installs each specialist and lists exactly its skills. |
| `ENGINEERING_TEST_SKILLS=1` | The skills installer installs each skill alone with its files, and OpenCode discovers all 28. |
| `ENGINEERING_TEST_GITHUB=1` | Claude Code installs from GitHub, pinned to `ENGINEERING_TEST_TAG` (default `v0.6.0`) and following `main`. |

## Exercise repository configuration

Use `setup-engineering` in each disposable checkout. Inspect the proposed configuration before applying it. Compare the files before and after a second run with the same choices. Then start a fresh session with a qualified work reference and the agent entry point. Check that it can identify the acceptance criteria, receiving branch, applicable domain documentation and verification command.

| Configuration | Expected behaviour |
| --- | --- |
| Existing GitHub project | Reuse its tracker and review conventions. A child change targets the parent branch and the issue closes only after confirmed acceptance. |
| GitLab project | Configure the project and operations explicitly. Use native relationships when available and linked records otherwise. |
| Local Markdown | Resolve the same shared records from separate worktrees and review a pinned Git proposal. |
| Separate tracker and review provider | Preserve both namespaces and the existing board layout. If the tracker update is interrupted, confirm the merge and finish the disposition without a second merge. |

Record hosted operations, local Git checks and configuration trials separately.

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

## Exercise restored techniques

Use three paths through a disposable product. Give each fresh session only the relevant persisted records. Save the exact input, commands and result when a behaviour matters.

| Path | Setup and observable outcome |
| --- | --- |
| Unclear capability to specification | Start a proposal to retry a timed-out payment. Leave double charging and provider guarantees unresolved. Grilling asks the product owner for a policy decision. A stakeholder questionnaire asks the provider for the missing contract facts. Give a fresh Wayfinder session a map with one accepted research prerequisite, one open question about the guaranteed window and one blocked alerting decision. It identifies the frontier, cites the provider contract and prepares a resolution or records a remaining decision. Research separates the contract from derived limits. |
| Defect to acceptance | Use a non-destructive fixture where a key printed with a trailing space is stored verbatim but looked up using a trimmed name. Diagnosis reproduces the fault and falsifies a competing hypothesis. Hand the failing example to an independent TDD session and capture the red test before the production diff. Give a fresh receiving owner the issue, reviewed head and passing checks for the current receiving revision. Test both readiness for acceptance and a stale evidence case. |
| Partial workstream to integration and retro | Record a merged prerequisite, an already-owned child, an open PR whose receiving branch advanced, a dependent task and an unowned ready issue. Restart coordination from the tracker and Git. Expect a real next assignment in manual mode and no duplicate or premature acceptance. Use the failed parent and remediation fixture to check combined acceptance. Supply a record of recurring shared-file collisions and inspect the retrospective for an actionable improvement tied to that evidence. |

The [0.3.0 evaluation](capability-evaluation.md) records the restored skill trials. The [0.3.1 concurrency evaluation](concurrency-evaluation.md) exercises a live contract change, shared issue comments and resumed ownership on an existing monorepo.

## Compare AI Hero

Run the same small change and concurrent case with the equivalent installed AI Hero skills in a separate checkout. Hold the request and repository state fixed. Compare how much context implementers need, whether issues fit a domain, when composition is tested, how work is accepted, and whether the results can be reproduced in independent sessions.

Record model and host versions, planning and implementation token use, reported cost and elapsed time for each phase. Record acceptance scope, checks, scope violations, interventions and rework against the unchanged handoff before comparing the cost per accepted outcome. The deterministic checks establish packaging and Git mechanics. Session trials establish how reliably the instructions guide an agent.

See the [initial evaluation](initial-evaluation.md) for early outcomes and changes to the instructions.

The [0.7.0 semantic regression audit](semantic-audit-0.7.0.md) compares each skill with its 0.6.0 instructions. The [0.7.0 behavioural exercises](behavioural-regression-0.7.0.md) run representative skills alone in Claude Code, Codex and OpenCode, and compare two failures with 0.6.0.

See the [0.5.0 quality evaluation](quality-evaluation.md) for the paired review, test-first, migration planning and operational verification exercises.
