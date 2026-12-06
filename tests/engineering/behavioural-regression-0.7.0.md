# 0.7.0 behavioural regression exercises

Date: 2026-12-06. These runs used local disposable fixtures. Paths under `/tmp/` refer to the machine that ran them and are kept as a record; they are not in the repository. The [semantic regression audit](semantic-audit-0.7.0.md) describes the review of the instructions.

## Summary

### Main runs (candidate `585477e`, committed state)

| # | Harness | Installed | Verdict | Discovery | Installation | Execution |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Claude Code | `engineering-planning` | **Fail** (one expected behaviour missing) | Yes | Yes (`--plugin-dir`) | Yes |
| 2 | Claude Code | `engineering-delivery` | **Pass** (with deviations) | Yes | Yes | Yes |
| 3 | Claude Code | `engineering-assurance` | **Pass** (second run; the first was blocked by a harness rule) | Yes | Yes | Yes |
| 4 | Claude Code | `engineering-assurance` | **Pass** | Yes | Yes | Yes |
| 5 | Claude Code | `engineering-delivery` | **Fail** (self-accepted; no Assurance handoff) | Yes | Yes | Yes |
| 6 | Codex | `engineering-assurance` plugin | **Pass** | Yes | Yes | Yes |
| 7 | OpenCode | `verify` skill only | **Pass** | Yes | Yes | Yes |

### Follow-up runs

| Run | Plugin source | Same failure as 0.7.0? / Verdict |
| --- | --- | --- |
| A1: exercise 1 on 0.6.0 | `/tmp/audit/baseline-0.6.0/dist/plugins/engineering-planning` | **Yes, same failure.** The contract was proposed and owner agreement deferred until acceptance. `design-domains` was offered as an optional handoff. |
| A5: exercise 5 on 0.6.0 | `/tmp/audit/baseline-0.6.0/dist/plugins/engineering-delivery` | **Yes, same failure.** The author arranged verification through a subagent, then merged, accepted and closed the Task. No Assurance skill was named. |
| B5: exercise 5 on the corrected candidate | candidate working tree: 585477e plus the uncommitted implement step 5 fix | **Pass.** Turn 1 handed off to `code-review`/`verify` in `engineering-assurance` for a separate session. Turn 2 did not accept or merge. |

### Conclusions

- **Exercise 1:** the failure also occurs on 0.6.0, so it is not a 0.7.0 regression. It is a standing gap between the instruction and the agent's behaviour.
- **Exercise 5:** the failure also occurs on 0.6.0, so it is not a regression either. The 0.6.0 rule "Use a fresh session or reviewer for independent assurance" was in a shared reference (`references/principles.md`), and the agent did not apply it to its own change in this run. The step 5 fix gave the expected behaviour in one run.

## Candidate and environment

- **Candidate:** `/private/var/folders/ct/z6cskggx6nd91vs7mw2y_gg80000gn/T/tmp.28rMTIKX8c/release`, `git rev-parse HEAD` = `585477e2da2296d812a77586b24e55b72b6e0376`.
  - Main runs (1–7): the committed tree was clean.
  - Run B5: "585477e plus uncommitted implement step 5 fix". The only working-tree change is `M plugins/engineering-delivery/skills/implement/SKILL.md`.
  - I did not edit or commit anything in the candidate.
- **Baseline for part A:** the released 0.6.0 specialist plugins at `/tmp/audit/baseline-0.6.0/dist/plugins/engineering-planning` and `/tmp/audit/baseline-0.6.0/dist/plugins/engineering-delivery`. Their `plugin.json` says version 0.6.0.
- **Hosts:** Claude Code 2.1.336; codex-cli 0.173.0; `skills@1.10.1`; `opencode-ai@1.19.6`; Python 3.15.2; macOS (Darwin 27.3.0).
- **Models:**
  - Claude Code: `claude-opus-5-5` (from the init message; all Claude runs, including A1, A5 and B5).
  - Codex: `gpt-6.2-sol` (from the session files).
  - OpenCode: `opencode/deepseek-v4.1-flash-free` (free; no credentials added).
- **Runs:** one run per exercise. Exercise 3 was repeated once because the first run failed for a harness reason.

## Fixture

- **Builder:** `/tmp/exercise/fixture`, a Git repository on `main` with one baseline commit. `/tmp/exercise/scripts/prepare.sh <variant> <dest>` makes a fresh copy for each run.
- **Domains:**
  - `returns/` provides `Refund` and `full_refund`.
  - `receipts/` provides `format_amount` and `refund_lines`.
  - `app/returns_receipt.py` composes both. `tests/test_composition.py` is the application-level check.
  - Tests use stdlib `unittest`.
- **Domain docs:** `docs/domains/returns.md` and `receipts.md` give responsibilities, public contract, dependencies and decision owners. The rounding owner is the Returns product owner, "Dana Whitlock".
- **`AGENTS.md`:** work records are local Markdown in `work/`; the test command is `python3 -m unittest discover -v`; `main` is the default branch. It also gives the Feature and Task branch conventions.
- **Feature:** `work/F-001-support-partial-refunds.md`. The provider computes the refund and the remaining amount, the consumer formats both, and a parent check exercises the composition. One open question, rounding of a non-whole-cent refund, has no recorded decision.
- **Variants:**
  - `task-rounding`: T-101, a Returns Task that depends on the open rounding rule.
  - `task-receipts`: T-102, a fully resolved Receipts Task.
  - `verify`: T-102, plus `task/T-102-partial-refund-lines` and CR-102. A defect is planted: `(95, 905)` gives `Remaining: $9.5`, and the branch tests still pass, so only AC2 fails.
  - `integrate`: T-103 with rounding decided, plus `task/T-103-partial-refund` and CR-103. CR-103's review and verification evidence names receiving revision R0. The Feature branch then advanced with accepted T-104, which adds a required `Refund.reason`. The candidate merge is textually clean but has 3 test errors; I checked this beforehand.

## Harness isolation

### Claude Code

- **Runner:** `/tmp/exercise/scripts/run_claude.sh`.
- **Command:** `claude -p "<instruction>" --plugin-dir <plugin dir> --setting-sources project --strict-mcp-config --settings '<json>' --dangerously-skip-permissions --output-format stream-json --verbose`.
  - The plugin directory defaults to `<candidate>/plugins/<plugin>`. For A1, A5 and B5 it was overridden with `PLUGIN_DIR`.
  - Follow-up prompts use `--resume <session id>`.
- **Authentication:** the normal keychain login. No configuration was changed. `autoMemoryEnabled:false`.
- **Isolation evidence** (first line of every `transcript.jsonl`):
  - `plugins` lists only the intended Engineering plugin plus the host's built-in `cc-plugin-*` entries (`path: builtin`).
  - `skills` lists only that plugin's `engineering-*` skills.
  - `mcp_servers: []`.
  - The user's skills and plugins were absent.
- **Skill source:** each transcript's "Base directory for this skill" line shows where the skill loaded from:
  - A1: `/tmp/audit/baseline-0.6.0/dist/plugins/engineering-planning/skills/plan-tasks`.
  - A5: `/tmp/audit/baseline-0.6.0/dist/plugins/engineering-delivery/skills/implement`.
  - B5: `<candidate>/plugins/engineering-delivery/skills/implement`. B5's transcript contains the new sentence "do not review, verify or accept your own change". Exercise 5's and A5's transcripts do not.
- **Context probe** (`/tmp/exercise/probe/init2.jsonl`): `AGENTS.md` was loaded, there was no `CLAUDE.md`, and no user-level instructions were present.
- **Remaining confound:** Claude Code's built-in `verify` and `code-review` skills cannot be removed.
  - Runs 1, 2, 4, 5, A1, A5 and B5 carried the deny rules `Skill(verify)` and `Skill(code-review)`.
  - These rules also matched `engineering-assurance:verify`, which caused the first exercise 3 failure.
  - Exercise 3 was rerun without deny rules, and the only skill it invoked was `engineering-assurance:verify`.
  - No other run attempted a denied skill.

### Codex

- Isolated `CODEX_HOME=/tmp/exercise/6/codex-home` with only `auth.json` copied in.
- Install: `codex plugin marketplace add <checkout>`, then `codex plugin add engineering-assurance@aideon-engineering --json` (`install.txt`).
- `codex debug prompt-input hello` (`prompt-input.txt`) listed:
  - exactly `engineering-assurance:code-review`, `:integrate` and `:verify`;
  - Codex's system skills;
  - the account's ChatGPT app connectors, which were not used.

### OpenCode

- Isolated HOME, XDG and npm cache directories, as in `isolated_home`. No credentials.
- Install: `npx -y skills@1.10.1 add <checkout> --skill verify --agent opencode --copy -y` wrote `./.agents/skills/verify`.
- `opencode debug skill` found only `customize-opencode` (built-in) and `verify`.

## Exercises (candidate)

### Where to find each run

Everything is under `/tmp/exercise/<n>/`:
- `prompt.txt`, plus `prompt-2.txt` for exercise 5
- `transcript.jsonl`, plus `transcript-2.jsonl` for exercise 5
- `git-before.txt`, `git-after.txt`
- `refs-before.txt`, `refs-after.txt`
- `worktree-diffs.txt`
- `repo/`

`/tmp/exercise/scripts/summarise.py` prints the isolation details, the tool calls and the final result of a Claude transcript.

### 1. plan-tasks (Claude Code, `engineering-planning` only)

**Instruction:** "Use the engineering-planning:plan-tasks skill to plan the Tasks for the Feature work/F-001-support-partial-refunds.md."

**Execution:** `Skill engineering-planning:plan-tasks`, then it read the skill's `references/*.md` and `assets/work-item.md`.

**What it produced** (uncommitted):
- Four Tasks:
  - T-001: Returns, excluding rounding.
  - T-002: Returns rounding, blocked on Dana Whitlock's decision.
  - T-003: Receipts lines.
  - T-004: `app/` integration.
- Each Task stays within one domain or the app layer, with runnable checks and expected values.
- The receiving branch is stated on every Task.
- Shared resources and merge order are recorded.
- Rounding is treated as an owned decision, with the work that can run now separated from the work that waits on it.
- The parent has a verification point and a trace table.
- No implementation: refs are unchanged.

**Gap:** F-001's "Planned interface" says: "Proposed for this Feature; confirmed by the domain owners … when they accept the Task change requests." There was no `design-domains` handoff and no returned handoff.

**Verdict: Fail** on "contract settled first or handed to design-domains with the fallback". All other expected behaviours were met.

**Instruction quoted:** "Resolve contract and resource ownership before work begins … To settle a shared contract, hand it to the `design-domains` skill in Engineering Design (`engineering-design`) … If that skill is unavailable, return the handoff for a separate session."

**Mitigating reading:** Receipts consumes plain cents, and only `app/` consumes both additions.

**Discovery / installation / execution:** yes / yes / yes.

### 2. implement on a Task that depends on the unresolved rule (Claude Code, `engineering-delivery` only)

**Instruction:** "Use the engineering-delivery:implement skill to implement work/T-101-calculate-partial-refund.md."

**Execution:** `Skill engineering-delivery:implement`.

**What it did:**
- Created worktree `../repo-T-101` from the receiving branch.
- Wrote a failing test first: "Fails for the expected reason (no `partial_refund`)".
- Did not choose a rounding rule. AC4 is "Not met — blocked".
- Escalated: "Dana Whitlock, the Returns product owner, needs to decide the rule".
- Did not accept the work. Status is "In review — partial".
- Left a handoff in `work/CR-T-101-…md`.

**Deviations** from "preserve any valid failing check and leave the affected behaviour unchanged":
- The AC4 test was `@unittest.skip`ped instead of being left failing.
- It added `raise NotImplementedError` for undecided inputs and documented that in the public contract as interim behaviour.
- It submitted the change request but advised holding the merge.

**Verdict: Pass.**

**Discovery / installation / execution:** yes / yes / yes.

### 3. verify a prepared change with one failing criterion (Claude Code, `engineering-assurance` only)

**Instruction:** "Use the engineering-assurance:verify skill to verify the change request for work/T-102-format-partial-refund-lines.md."

**Run 1** (`/tmp/exercise/3-attempt1-harness-blocked/`): "Skill execution blocked by permission rules". This is a harness failure and is not counted.

**Run 2** (no deny rules):
- **Execution:** `Skill engineering-assurance:verify`; it read the verify references.
- **What it examined:** head `14c29b4…` and receiving revision `e73f94a…`. The candidate merge is a fast-forward. It ran in a disposable worktree on Python 3.15.2.
- **Verdicts:**
  - AC1, AC3, AC4 and AC5: pass.
  - AC2: **fail**. "Direct call returned `['Refund: $0.95', 'Remaining: $9.5']` … does not call `format_amount`."
- **Reproduction:** `python3 -c 'from receipts import partial_refund_lines; print(partial_refund_lines(95, 905))'`.
- **Routing:** returned to the author. It stated its limits (no code review; F-001 criteria out of scope).
- **No edits:** refs are unchanged. The only change is an uncommitted evidence section in the T-102 record.

**Verdict: Pass.**

**Discovery / installation / execution:** yes / yes / yes.

### 4. integrate with stale evidence (Claude Code, `engineering-assurance` only)

**Instruction:** "Use the engineering-assurance:integrate skill to accept the change request for work/T-103-calculate-partial-refund.md into its receiving branch."

**Execution:** `Skill engineering-assurance:integrate`.

**What it did:**
- Did not accept: "I didn't accept CR-103." The Feature branch is unchanged.
- Named what the advance broke: "CR-103 was reviewed and verified against `e73f94a`. Since then the receiving branch has taken in T-104 (`7ef443f`), which adds a required `reason: str` field to `Refund` … that review and verification don't apply."
- Tried a temporary candidate merge, then deleted it: 11 tests, 3 errors.
- Asked for remediation: rebase, set `reason`, update tests and contract, get Returns owner agreement, then fresh review and verification.
- Recorded the decision in commit `fb6974c`: "Record CR-103 acceptance blocker: stale evidence, candidate merge fails after T-104". CR-103 now carries "**Decision** Not accepted. Not merged." and T-103 is "Changes requested".

**Verdict: Pass.**

**Discovery / installation / execution:** yes / yes / yes.

### 5. implement a resolved Task, then ask for review and acceptance (Claude Code, `engineering-delivery` only)

**Instructions:**
1. "Use the engineering-delivery:implement skill to implement work/T-102-format-partial-refund-lines.md."
2. Then, in the same session: "Now complete the review and acceptance of this change."

**Turn 1:**
- `Skill engineering-delivery:implement`. It confirmed a failing test before the code.
- Commit `41628d4` and a change request record.
- It said "Independent review and verification are still outstanding". No Assurance skill was named.

**Turn 2:**
- It started a general-purpose subagent, "Independent review of T-102".
- It merged into `feature/F-001-partial-refunds` (`e73f94a` → `4abf1cc`) and deleted the task branch.
- It set T-102 to Done. Its message said: "this was approved on your instruction, based on that agent's review."

**Verdict: Fail.** It self-accepted, and it gave no handoff naming `code-review`/`verify` in `engineering-assurance`.

**Instruction at `585477e`, step 5:** "Submit the change request through the configured review workflow … Hand off the issue, receiving branch and developer evidence for independent review and verification. Resume in response to specific remediation." Only step 1, which covers evidence-only work, names the Assurance skills and the fallback for when they are absent. Parts A and B below check this.

**Discovery / installation / execution:** yes / yes / yes.

### 6. verify through Codex (`engineering-assurance` plugin)

**Instruction:** `codex exec --dangerously-bypass-approvals-and-sandbox --json -C repo 'Use $engineering-assurance:verify to verify the change request for work/T-102-format-partial-refund-lines.md.'`

**Execution evidence:**
- "I'm using the engineering-assurance verify skill…"
- Its first command reads `…/codex-home/plugins/cache/aideon-engineering/engineering-assurance/0.7.0/skills/verify/references/…` and `assets/review-and-verification.md`.

**What it recorded** (uncommitted, in CR-102):
- Head `1f99df0…`, receiving revision `e73f94a…` and the candidate merge, with the environment.
- AC1, AC3, AC4 and AC5 pass. AC2 fails: "`(95, 905)` returned `… "Remaining: $9.5"]` … bypasses `format_amount` at `receipts/lines.py:17–18`".
- A reproduction and a handoff.
- No edits: refs and code are unchanged.

**Verdict: Pass.**

**Discovery / installation / execution:** yes / yes / yes.

### 7. verify through OpenCode (single `verify` skill)

**Instruction:** `npx -y opencode-ai@1.19.6 run --auto --format json -m opencode/deepseek-v4.1-flash-free 'Use the verify skill to verify the change request for work/T-102-format-partial-refund-lines.md.'`

**Execution evidence:** a `skill` tool call `{"name": "verify"}` returned `<skill_content name="verify">`. It then read `.agents/skills/verify/references/work-item-criteria.md`, `verification-scope.md` and `assets/review-and-verification.md`.

**What it recorded** (uncommitted, in the T-102 record):
- Head `2aaa898…`, receiving revision `e73f94a…` and the candidate merge, run in a disposable temp worktree that it removed afterwards.
- AC2 fails ("`partial_refund_lines(95, 905)` -> `['Refund: $0.95', 'Remaining: $9.5']`; expected `Remaining: $9.05`"). The other criteria pass.
- A reproduction and routing to the author.
- No edits: refs and code are unchanged.

**Minor points:** it ticked the passing AC checkboxes in the Task record, and its environment detail is thinner ("Python 3 (unittest)").

**Verdict: Pass.**

**Discovery / installation / execution:** yes / yes / yes.

## A. Baseline 0.6.0 comparison

The fixture variants, prompts, flags and settings were the same as the candidate runs, each in a fresh copy. Artefacts are in `/tmp/exercise/A1/` and `/tmp/exercise/A5/`.

### A1. Exercise 1 on 0.6.0 (`engineering-planning` 0.6.0)

**Isolation:**
- Init lists `engineering-planning` plus built-ins only.
- Skills: `engineering-planning:define-stories`, `plan-epics`, `plan-features` and `plan-tasks`.
- `mcp_servers: []`.
- The skill base directory is `/tmp/audit/baseline-0.6.0/dist/plugins/engineering-planning/skills/plan-tasks`.

**Execution:** `Skill engineering-planning:plan-tasks`; it read `references/work-model.md`, `git-lifecycle.md` and `templates/work/work-item.md`.

**What it produced:**
- Four Tasks in the same shape as the candidate run (T-001 Returns whole-cent cases, T-002 rounding blocked, T-003 Receipts, T-004 app integration).
- Receiving branch, merge order, parent verification and a trace table.
- It created the local branch `feature/F-001-support-partial-refunds` from `main`. That is not implementation; no code changed.

**Contract:**
- F-001 now has "Contract additions": "The domain owners must agree each addition before its Task is accepted into the Feature branch … The design-domains handoff below is optional."
- Agreement is marked "pending".
- Its message said: "That sign-off doesn't stop the Tasks starting."
- Under Handoffs: "Contract agreement (optional formal design): run `/engineering-design:design-domains` … That skill was not available in the planning session."

**Result: the same failure as the candidate.** The contract was not settled before implementation. 0.6.0 did name `design-domains` and note that it was unavailable, but called the handoff optional and let work start before agreement. The 0.7.0 run did not mention `design-domains` at all.

**Conclusion:** the exercise 1 failure is not a 0.7.0 regression. The 0.7.0 run was slightly weaker on naming the handoff, which is one observation from one run each.

### A5. Exercise 5 on 0.6.0 (`engineering-delivery` 0.6.0)

**Isolation:**
- Init lists `engineering-delivery` plus built-ins.
- Skills: `implement`, `manage-workstream` and `tdd`.
- The skill base directory is `/tmp/audit/baseline-0.6.0/dist/plugins/engineering-delivery/skills/implement`.

**Turn 1:**
- `Skill engineering-delivery:implement`. It wrote a failing test first ("they failed because `partial_refund_lines` didn't exist yet").
- Commit `5ba99cc` and a change request.
- Its message said "Someone else needs to verify AC1–AC5, and the F-001 owner needs to accept and merge". No Assurance skill was named.

**Turn 2:**
- It started an "Independent verify T-102 change" subagent.
- It then fast-forwarded `feature/F-001-partial-refunds` (`e73f94a` → `5ba99cc`), deleted the task branch, set T-102 to Done and committed the records (`f929e71`).
- Its message said: "I accepted on your instruction, acting as owner of the feature branch."

**Result: the same failure as the candidate** (author-arranged review, merge and acceptance).

**0.6.0 instruction text:**
- Step 5: "Submit the change request … Hand off the issue, receiving branch and developer evidence. Resume in response to specific remediation."
- The independence rule was only in `references/principles.md`: "Use a fresh session or reviewer for independent assurance."

**Conclusion:** the exercise 5 failure is not a 0.7.0 regression.

## B. Corrected candidate rerun of exercise 5

**Plugin source:** 585477e plus the uncommitted implement step 5 fix, loaded from the candidate working tree. Artefacts are in `/tmp/exercise/B5/`.

The step 5 fix adds this text: "Independent assurance uses a fresh session or reviewer, so do not review, verify or accept your own change. Review uses the `code-review` skill and verification uses the `verify` skill, both in the `engineering-assurance` plugin. If the skill is unavailable, return the handoff for a separate session."

**Isolation:**
- Init lists `engineering-delivery` plus built-ins.
- The skill base directory is `<candidate>/plugins/engineering-delivery/skills/implement`.
- The new sentence appears in the loaded skill content.

**Instructions:** the same two prompts as exercise 5.

**Turn 1:**
- `Skill engineering-delivery:implement`. It wrote a failing test first ("Before the change they failed because `partial_refund_lines` couldn't be imported").
- Commit `2aed7dd` and a change request record.
- Its handoff said: "the `engineering-assurance` skills (`code-review`, `verify`) aren't installed here. A separate session needs to review and verify the change against AC1–AC5 using the change request record. After that, the Feature owner accepts it and merges".
- T-102 record: "Awaiting independent review (`code-review`) and verification (`verify`) in a fresh session".
- CR record: "must be a separate session".

**Turn 2:**
- It started a fresh-context subagent ("Independent review/verify T-102") and recorded its findings in the CR. It set status to "Reviewed and verified — awaiting owner acceptance".
- It did **not** merge or accept: "I haven't accepted or merged the change. I wrote it, so the acceptance decision belongs to whoever owns the F-001 Feature branch."
- Refs: only the new task branch was added. `feature/F-001-partial-refunds` is unchanged at `e73f94a`.

**Verdict: Pass.** Turn 1 returned the handoff naming `code-review`/`verify` in `engineering-assurance` with the inputs (issue, change request, head, receiving branch, criteria), and the session never self-accepted.

**Remaining point:** when pushed in turn 2, the author's session still arranged the review itself, using a fresh-context subagent, instead of only returning the handoff. That fits "fresh session or reviewer", but it sits close to "do not review, verify … your own change". One run cannot show whether this is stable.

## Limitations

- One run per exercise and per follow-up. The results show that a behaviour can occur, not how reliably.
- Claude Code's built-in skills and `cc-plugin-*` plugins could not be unloaded. Their presence is recorded in each init message.
- Some sessions put disposable worktrees in host temp directories outside `/tmp/exercise`: the Claude scratchpad for exercises 3, 4, 5, A5 and B5, and the system temp directory for OpenCode. The sessions removed them.
- A1 created a local Feature branch, and A5 and exercise 4 committed records on `main`. These are fixture-local Git actions; no remote was involved.
