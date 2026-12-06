# 0.7.0 semantic regression audit

Release 0.7.0 changes how Engineering is distributed. Its methodology should be unchanged. This audit compares each of the 28 skills with its 0.6.0 instructions and the supporting material those instructions linked to.

- Baseline: tag `v0.6.0` (`b8dc965`). The 0.6.0 skill sources are in `plugins/engineering/skills/`. They linked to `plugins/engineering/references/` and `plugins/engineering/templates/`.
- Candidate: commit `e012eb4` on branch `engineering-0.7.0-native-marketplace`. The corrections were made after that commit.
- Method: one reviewer for each plugin. Each reviewer read the baseline and the candidate directly, classified each material instruction, and corrected the candidate. The [methodology documents](../../docs/methodology/) served as the reference.

## Classifications

| Classification | Meaning | Treatment |
| --- | --- | --- |
| Preserved | The instruction keeps its meaning and place. | None |
| Relocated | The instruction keeps its meaning in another file inside the skill. | None |
| Adapted | The wording changed so the skill can run on its own, and the meaning is the same. | None, unless the meaning shifted. Shifted meanings were corrected. |
| Removed | An obligation that applied to the skill in 0.6.0 is missing. | Restored, unless the reviewer judged it outside the skill's activity |
| Introduced | A new instruction. | Removed, unless it is the fallback needed to run without the destination skill |

## Findings

| Skill | Removed and restored | Meaning shifted and corrected |
| --- | --- | --- |
| `plan-tasks` | The domain definition and Task sizing signals from the domain model. The Task completion definition. "The parent branch is the base for subsequent work." The domain-model rule to agree a contract with affected owners before concurrent implementation depends on it, found missing by the [behavioural exercises](behavioural-regression-0.7.0.md#d-further-plan-tasks-correction-rerun-of-exercise-1). | Step 3 now states the readiness condition: a Task that depends on an unresolved shared contract is blocked, and the `design-domains` handoff is returned. |
| `integrate` | What to record as evidence. The author's duties for the parent change request. | The "Shared interface changes" and "Requirements change" rows had become confirmations. They again require the integrator to record, notify, resolve, update and rescope. |
| `code-review` | None | A past result again needs a recorded reason, the environment and the command or check link. The two handoffs to `verify` now have the fallback. |
| `intake` | The issue handoff: who verifies and where, the link to a proposal, qualified references, tracker fallbacks, and technical requirements. | Step 3 again passes on dependencies and unresolved questions. |
| `engineering-guide` | "Resolve only missing information that affects the current action." | The fallback for an unavailable skill again passes the work record links, dependencies and open questions. It no longer tells the agent to write to the work record. |
| `setup-engineering` | Reusing an existing branch and worktree when resuming. Release follows the rest of the branch stack. | None |
| `triage` | None | Domain discovery again covers the glossary, requirements, contracts and ADRs at the relevant revision. An unclarified request stays in its current state when `grill-with-docs` is unavailable. |
| `manage-workstream` | Full recovery from an interrupted tracker update. Where the combined result is verified. Leaving dependent work blocked while a requirement or contract conflicts. | None |
| `implement` | Historical records and retrieval of retired records. Moving accepted proposal content to its canonical home. The rule that independent assurance uses a fresh session or reviewer, found missing by the [behavioural exercises](behavioural-regression-0.7.0.md#b-corrected-candidate-rerun-of-exercise-5). | Step 5 now names `code-review` and `verify` in `engineering-assurance`, with the fallback. It allows a fresh, independently instructed assessment and reserves acceptance and merge for the receiving owner. |
| `tdd` | None | Interface contracts: a design issue found during implementation returns to the contract owner, and affected work is revisited. The added ban on changing a contract inside the test-first loop was removed. |
| `design-domains` | Discovering domain documentation. Requirement identity. The engineering obligations table. Retrieving a retired record. | None |
| `specify`, `improve-codebase-architecture` | None | The transitions to `design-domains` now name the plugin, give the inputs and end with the fallback. |
| `grill-with-docs` | Removing obsolete artefacts, current-state wording and superseded ADR retention. | The handoff again names its durable source, the next skill and the owner. |
| `wayfinder` | When a decision is reopened: reassessing dependent work, recording contract changes and deciding evidence validity. | The handoff again names the next skill and the owner. |
| `diagnosing-bugs` | Checks before removing a worktree or branch. Contents of the change request. | None |
| `grill-me`, `grill-with-docs`, `wayfinder` | The separator between grilling rounds | None |
| `handoff`, `retro` | None | The skills now name the plugin for each skill they refer to. |

The other skills had no material removals. No reviewer found a new engineering capability. The only new instructions kept are the fallback sentences for an unavailable skill, the `license` lines in the frontmatter and the map from skills to plugins in `engineering-guide`.

## Shared material

Templates in `assets/` are byte-identical across their producing skills and to their 0.6.0 sources. The tests compare them.

References with the same name in several skills must be byte-identical, unless the test lists them as adapted with a reason:

| Reference | Copies | Reason they differ |
| --- | --- | --- |
| `DEEPENING.md` | `design-domains`, `improve-codebase-architecture` | Each links to that skill's own boundary reference. |
| `developer-testing.md` | `implement`, `tdd` | The author and the test-first loop apply the rules differently. |
| `git-lifecycle.md` | `setup-engineering`, `implement`, `manage-workstream` | Setup configures the lifecycle, implementation authors changes and the manager coordinates. |
| `requirements-reasoning.md` | `specify`, `define-stories` | Each keeps the section that skill linked to in 0.6.0. |

`SECURITY.md`, `OPERATIONS.md`, `QUALITY-CHECKS.md`, `grilling.md` and `staged-changes.md` are identical copies.

## Open judgements

- `improve-codebase-architecture` tracks delivery work in the configured tracker. It does not hand off to the planning skills, and in 0.6.0 it did not plan delivery either.
- Requirement identity and the obligations table were restored to `design-domains` because 0.6.0 linked the whole documentation model. The skill rarely edits requirements.
- The fallbacks in `integrate` and `retro` say what to return instead of using the standard sentence. Their meaning is the same.
- The guard in `triage` goes slightly beyond the standard fallback sentence. The definition of `ready-for-agent` already implies it.

## Detailed tables

### engineering-core: 0.6.0 → 0.7.0 semantic regression audit

Candidate: `plugins/engineering-core/skills/` at `e012eb4` plus the edits below (uncommitted). Baseline: ``v0.6.0`:plugins/engineering/`.
Tests: `python3 -B -m unittest discover -s tests/engineering` → 14 tests, OK (5 skipped), after the edits.

#### intake

0.6.0 linked the whole work model (`references/work-model.md`), `principles.md#match-the-process-to-the-change`, and other skills. The material parts of the work model for intake are Delivery levels, the Task-domain rule from Decomposition, Issue handoff and the tracking-capability fallbacks. The 0.7.0 `references/delivery-levels.md` kept only part of the Issue handoff paragraph.

| Instruction | 0.6.0 source | Classification | 0.7.0 location | Action |
| --- | --- | --- | --- | --- |
| Steps 1–3 core flow (identify outcome, domains, level; search tracker; link equivalent work; resolve first blocking uncertainty; return classification, existing work and one next activity) | intake/SKILL.md | Preserved | intake/SKILL.md | None |
| Level table, skip levels, mixed children, start at any level, nature independent of level | work-model.md#delivery-levels | Relocated | references/delivery-levels.md | None |
| Technical requirements can describe system obligations; operational or administrative stories for quality attributes | work-model.md#delivery-levels | Removed | references/delivery-levels.md | Restored (0.6.0 wording) |
| Task within one domain or package; split across domains, settle shared contracts first, say where combined result is verified | work-model.md#decomposition step 3 | Relocated | references/delivery-levels.md | None |
| Record outcome, scope, domains, requirement/design links, dependencies, parent, acceptance criteria in proportion; readiness test | work-model.md#issue-handoff | Relocated | references/delivery-levels.md#issue-handoff | Section renamed back to "Issue handoff"; paragraph restored in 0.6.0 order |
| Identify who verifies the outcome and where, when unclear | work-model.md#issue-handoff | Removed | references/delivery-levels.md#issue-handoff | Restored |
| Link a proposed specification when reasoning or change spans issues | work-model.md#issue-handoff | Removed | references/delivery-levels.md#issue-handoff | Restored (as plain text; no link outside skill) |
| Use configured tracker and readiness conventions to resolve qualified work references | work-model.md#issue-handoff | Removed | references/delivery-levels.md#issue-handoff | Restored |
| Intake routes; triage assesses readiness and disposition | work-model.md#issue-handoff | Preserved | references/delivery-levels.md#issue-handoff | None |
| Use the work item template to publish or assess a record independently of where its information is stored | work-model.md#issue-handoff | Removed (template not shipped with intake) | references/delivery-levels.md#issue-handoff | Adapted: "These fields can be native tracker fields, links or sections of the work item." |
| Fallbacks when tracker lacks native identity, hierarchy, dependency support | work-model.md#work-tracking-capabilities | Removed | references/delivery-levels.md#issue-handoff | Restored as one sentence (identity, hierarchy, dependencies only; ownership and completion are not intake's activity) |
| Routing to grill-with-docs, diagnosing-bugs, research, prototype, specify, design-domains | intake/SKILL.md step 2 | Adapted (links → skill + plugin names) | intake/SKILL.md step 2 | None |
| Smallest set of activities when several routes fit | principles.md#match-the-process-to-the-change | Adapted (rule inlined) | intake/SKILL.md step 3 | None |
| Handoff inputs on transition: outcome, work item, linked records; keep recorded dependencies and unresolved questions with the artefact | principles.md#workflow-transitions (via principles link) | Adapted, partly removed (dependencies and unresolved questions missing) | intake/SKILL.md step 3 | Added "recorded dependencies and the unresolved questions"; added a pointer to the Issue handoff section so step 3 uses it |
| Fallback when next skill is unavailable | (none) | Introduced (standard fallback) | intake/SKILL.md step 3 | Kept (minimum for independent execution) |

#### engineering-guide

| Instruction | 0.6.0 source | Classification | 0.7.0 location | Action |
| --- | --- | --- | --- | --- |
| Opening: situation, settled facts, blockers, what next session needs; short route, first action and input, then stop; only outcome-changing activities | engineering-guide/SKILL.md | Preserved | SKILL.md | None |
| Route table (10 situations) | engineering-guide/SKILL.md | Adapted (links → skill names); routes unchanged | SKILL.md | None |
| Use setup-engineering when conventions need establishing; existing clear conventions sufficient | engineering-guide/SKILL.md | Preserved | SKILL.md | None |
| Start at agent entry point; open only needed guidance (tracker, triage roles, Git workflow, domain docs, verification) | principles.md#discover-repository-configuration | Adapted (inlined) | SKILL.md | None |
| Resolve only missing information that affects the current action | principles.md#discover-repository-configuration | Removed | SKILL.md | Restored |
| "Where the skills are" plugin map | (none) | Introduced | SKILL.md | Kept: minimum needed to name destination skill and plugin under 0.7.0 distribution |
| Fallback when a recommended skill is unavailable: "give the user the intended outcome and the input the skill needs" | principles.md#workflow-transitions | Adapted with meaning shift (dropped link to work item/proposal/decision/evidence, recorded dependencies, unresolved questions, and "Complete the current activity within its own scope") | SKILL.md "Where the skills are" | Corrected to the 0.6.0 content and ended with the standard fallback sentence |
| API field migration example | engineering-guide/SKILL.md | Preserved | SKILL.md | None |
| Session boundaries paragraph | engineering-guide/SKILL.md | Preserved | SKILL.md | None |
| Phase-boundary questions 1, 2, 4, 5 | PHASE-BOUNDARIES.md | Relocated | references/PHASE-BOUNDARIES.md | None |
| Q3: use handoff when context must travel; preserve source records; include information or pointers | PHASE-BOUNDARIES.md | Adapted (link → skill + plugin) | references/PHASE-BOUNDARIES.md | None |
| Q3 fallback: "write the handoff in the work record for the next session" | (none) | Introduced, meaning shift: a tracker write that the handoff skill only makes "when authorised"; not the standard fallback | references/PHASE-BOUNDARIES.md | Replaced with the standard "If that skill is unavailable, return the handoff for a separate session." |

Phase-boundary check: no change to the five questions or their order. No wording found that lets a session move past review, verification or acceptance when a destination is missing; the guide still says "then stop".

#### setup-engineering

0.6.0 linked `git-lifecycle.md` "for merge confirmation, recovery and history retention before drafting the Git workflow". 0.7.0 adapted the relevant parts into `references/git-lifecycle.md` (a skill-specific file; other skills' `git-lifecycle.md` copies have different content).

| Instruction | 0.6.0 source | Classification | 0.7.0 location | Action |
| --- | --- | --- | --- | --- |
| Inspect, Recommend, Preview and apply, Check and repeat sections | setup-engineering/SKILL.md | Preserved (link targets only) | SKILL.md | None |
| Seeds (9 templates) | setup-engineering/templates/* | Relocated, byte-identical | assets/* | None (verified with `cmp`) |
| Receiving branch, worktree, naming, record and confirm receiving branch; read refs, fetch authoritative remote; short-lived branches | git-lifecycle.md#establish-execution | Relocated | references/git-lifecycle.md#receiving-branches-and-worktrees | None |
| Reuse a work item's existing branch and worktree when resuming, after checking pending changes and other active authors | git-lifecycle.md#establish-execution | Removed (interrupted-work recovery invariant) | references/git-lifecycle.md | Restored |
| Merge into receiving branch; confirm actual merge and definition of done; explicit closure; link merge and acceptance; child closure = parent acceptance | git-lifecycle.md#submit-accept-and-close steps 3–4 | Relocated | references/git-lifecycle.md#merge-confirmation | None |
| Release or arrival on default branch follows the rest of the branch stack | git-lifecycle.md#submit-accept-and-close step 4 | Removed | references/git-lifecycle.md#merge-confirmation | Restored |
| Durable Markdown record for acceptance where no native facility | git-lifecycle.md#submit-accept-and-close step 2 | Relocated | references/git-lifecycle.md | None |
| Tracker update fails after merge: recover disposition, use landed revision for squash/rebase, complete only outstanding update | git-lifecycle.md#submit-accept-and-close step 4 | Relocated | references/git-lifecycle.md#recovery | None |
| Remove refs only after checking unpublished work, dependencies, historical records; preserve exact revision in durable ref; verify from fresh fetch | git-lifecycle.md#establish-execution + documentation-model.md#retrieve-a-retired-record | Adapted (retrieval rule inlined) | references/git-lifecycle.md#history-retention | None |

#### triage

| Instruction | 0.6.0 source | Classification | 0.7.0 location | Action |
| --- | --- | --- | --- | --- |
| Roles, state machine, invocation, show-attention buckets, quick override, needs-info template, resume | triage/SKILL.md | Preserved | SKILL.md | None |
| Agent brief | triage/AGENT-BRIEF.md | Relocated, identical | references/AGENT-BRIEF.md | None |
| Work item structure | templates/work/work-item.md | Relocated, identical (also identical to plan-tasks copy) | assets/work-item.md | None |
| Category independent of delivery level | work-model.md#delivery-levels | Adapted (levels named inline) | SKILL.md | None |
| Accepted change requests follow integrate | triage/SKILL.md → integrate#accept-a-change-request | Adapted: skill + plugin, handoff inputs (change request, work item, receiving branch, criteria) match integrate's step 1; standard fallback | SKILL.md Roles | None; does not treat a CR as accepted when integrate is missing |
| Discover domain documentation: start from issue links and documentation map; domain-local; neighbouring records; inspect code when record missing | documentation-model.md#discover-domain-documentation | Adapted | SKILL.md step 1 | None |
| Find glossary, requirements, public contracts and ADRs for the affected domain at the relevant revision | documentation-model.md#discover-domain-documentation | Removed (requirements, contracts and revision scope dropped) | SKILL.md step 1 | Restored (0.6.0 wording) |
| Grill via grill-with-docs | triage/SKILL.md step 4 | Adapted (skill + plugin, inputs, standard fallback) | SKILL.md step 4 | Added "and keep the current state until the intent is agreed" so step 5 cannot mark an unclarified request ready when the destination is missing |

#### Counts

| Skill | Preserved | Relocated | Adapted | Removed | Introduced |
| --- | --- | --- | --- | --- | --- |
| intake | 2 | 3 | 3 | 6 | 1 |
| engineering-guide | 4 | 1 | 4 | 1 | 2 |
| setup-engineering | 1 | 5 | 1 | 2 | 0 |
| triage | 1 | 2 | 4 | 1 | 0 |

(Adapted rows with a meaning shift: engineering-guide fallback, intake handoff inputs. Both corrected.)

#### Changes needed elsewhere

- Assets: none. setup-engineering seeds are byte-identical to 0.6.0 templates; triage `assets/work-item.md` matches 0.6.0 and the plan-tasks copy.
- Shared references: `setup-engineering/references/git-lifecycle.md` was edited. Same-named files exist in `engineering-delivery/skills/implement/references/` and `engineering-delivery/skills/manage-workstream/references/`, but each is a different skill-specific extract; check whether those copies also lost the "reuse existing branch and worktree when resuming" and "release follows the branch stack" sentences. No other edited reference file has a same-named copy.

#### Uncertain judgements

- Tracking-capability fallbacks (identity, hierarchy, dependencies) restored to intake: 0.6.0 linked the whole work model, not that section. I judged it material because intake links work and parents, and local trackers need the fallback.
- Triage "keep the current state until the intent is agreed": the `ready-for-agent` definition ("fully specified") already implies it, so this is a guard rather than a new obligation. Remove it if only the bare standard fallback is wanted.
- The work-item template reference in intake was adapted to a sentence rather than shipping a copy of `work-item.md` in intake's `assets/`.

### Engineering Discovery: 0.7.0 semantic regression audit

Candidate: `plugins/engineering-discovery/skills/` at `e012eb4` (worktree). Baseline: ``v0.6.0`:plugins/engineering/`.
Tests after edits: `python3 -B -m unittest discover -s tests/engineering` → 14 run, OK (5 skipped).

#### Grilling technique copies

| Copy | Content compared with `grilling/SKILL.md` body | Finding |
| --- | --- | --- |
| `grill-me/references/grilling.md` | Identical except a `# Grilling` heading, and (before fix) the `---` separator between Q1 and Q2 in the round format was missing | Restored the separator |
| `grill-with-docs/references/grilling.md` | Same as above | Restored the separator |
| `wayfinder/references/grilling.md` | Same as above | Restored the separator |

Judgement: the copied technique text should be identical to the `grilling` skill body and to each other. The only legitimate difference is the added `# Grilling` heading, which a reference file needs because it has no frontmatter. The three copies are now byte-identical (md5 `628abfbb…`) and differ from the `grilling` body only by that heading. The differences between the skills are carried in each skill's own `SKILL.md`, not in the copied technique:

- `grilling`: the technique only (design tree, frontier rounds, recommended answers, facts versus decisions, completion and recap).
- `grill-me`: user-invoked (`disable-model-invocation`), conversation-only output (decisions and open questions returned in the conversation), escalates to `grill-with-docs` when repository evidence or a durable proposal is needed.
- `grill-with-docs`: user-invoked, repository-grounded (glossary, requirements, contracts, ADRs, callers, tests), persists decisions to a decision record, proposal or handoff, hands to `specify` or `design-domains`, escalates to `wayfinder` for multi-session dependent decisions.
- `wayfinder`: uses grilling as the default HITL ticket activity and for naming the destination and mapping the frontier, with the technique as a fallback when `grill-me`/`grill-with-docs` are unavailable.

All these 0.6.0 distinctions remain in 0.7.0.

#### grilling

| Instruction | 0.6.0 source | Classification | 0.7.0 location | Action |
| --- | --- | --- | --- | --- |
| Whole technique (design tree, rounds, frontier, format, "yes" accepts, recompute frontier, facts are agent's job, decisions are user's, done criteria and recap) | `grilling/SKILL.md` | Preserved | `grilling/SKILL.md` | None |
| Licence line in frontmatter | n/a | Introduced (distribution metadata, not behaviour) | frontmatter | None |

Counts: Preserved 1, Relocated 0, Adapted 0, Removed 0, Introduced 0 (behavioural).

#### grill-me

| Instruction | 0.6.0 source | Classification | 0.7.0 location | Action |
| --- | --- | --- | --- | --- |
| Use the grilling technique to challenge the plan | `grill-me/SKILL.md` → `grilling/SKILL.md` | Relocated (copy) | `references/grilling.md` | Restored the missing `---` separator in the round format |
| Return agreed decisions and open questions in the conversation | `grill-me/SKILL.md` | Preserved | `SKILL.md` | None |
| Escalate to `grill-with-docs` for repository evidence or a durable proposal | `grill-me/SKILL.md` | Adapted (named skill and plugin, standard unavailable fallback) | `SKILL.md` | None |
| User-invoked only | frontmatter | Preserved | frontmatter | None |

Counts: Preserved 2, Relocated 1, Adapted 1, Removed 0 (one format detail restored inside the relocated copy), Introduced 0.

#### grill-with-docs

| Instruction | 0.6.0 source | Classification | 0.7.0 location | Action |
| --- | --- | --- | --- | --- |
| Step 1: locate glossary, requirements, contracts, ADRs; check claims against callers, implementation, tests; surface contradictions | `SKILL.md` step 1 | Preserved | `SKILL.md` step 1 | None |
| Domain language guidance (glossary, scenarios, precise terms, boundary translation, record terms in proposal, glossary entry structure) | `design-domains/DOMAIN-LANGUAGE.md`, `templates/architecture/glossary-and-adr.md#glossary-entry` | Relocated | `references/domain-language.md` | None |
| Step 2: grilling technique, facts from sources, examples and failure cases, user decides with evidence and recommendation | `SKILL.md` step 2, `grilling/SKILL.md` | Preserved / Relocated | `SKILL.md`, `references/grilling.md` | Restored `---` separator in copy |
| Step 3: record decisions, assumptions, proposed terminology/ADR changes, baseline and evidence | `SKILL.md` step 3 | Preserved | `SKILL.md` step 3 | None |
| Decision record structure | `wayfinder/DECISION-RECORDS.md#tickets` | Adapted | `references/records.md#decision-record` | None (claiming and map wiring are wayfinder concerns, not grill-with-docs) |
| Proposed specification: durable location, contents, depth, update on change, template | `documentation-model.md#proposed-specification`, `templates/requirements/proposed-specification.md` | Relocated | `references/records.md`, `assets/proposed-specification.md` (byte-identical to 0.6.0 template) | None |
| Remove obsolete development artefacts after acceptance | `documentation-model.md#proposed-specification` | Removed | `references/records.md#proposed-specification` | Restored |
| Accepted content moves via change request; authoritative when merged | `documentation-model.md` | Adapted | `references/records.md` | None |
| Current docs describe the resulting requirement without a change narrative (issue records the change) | `documentation-model.md#current-state-documentation` | Removed | `references/records.md` | Restored |
| Requirement identifier keep/retire/no reuse; glossary entries; ADR significance and content; no ADR ID reuse | `documentation-model.md` | Relocated | `references/records.md` | None |
| Keep superseded ADRs while rationale helps; point to immutable revision and former path before removal | `documentation-model.md#architectural-decisions-and-history` | Removed | `references/records.md` | Restored (historical documentation invariant) |
| Handoff: goal, next action, repo and revisions, decisions, open questions; reference not duplicate; redact | `handoff/SKILL.md`, `templates/delivery/handoff-and-integration.md` | Adapted | `references/records.md#handoff` | Restored three omitted items: durable source of progress is the issue/decision/proposal; name the relevant skill for the next action; current or next owner |
| Step 4: hand to `specify` or `design-domains`; `wayfinder` for multi-session blocking decisions | `SKILL.md` step 4 | Adapted (plugin named, inputs listed, standard fallback) | `SKILL.md` step 4 | None |

Counts: Preserved 3, Relocated 4, Adapted 5, Removed 3 (all restored), Introduced 0.

#### wayfinder

| Instruction | 0.6.0 source | Classification | 0.7.0 location | Action |
| --- | --- | --- | --- | --- |
| Destination, shared map, decision tickets; tracker guidance; decide before planning delivery; refer by name | `SKILL.md` intro and sections | Preserved | `SKILL.md` | None |
| Hand clear route to `specify` with resolutions, baseline, constraints, uncertainty | `SKILL.md#decide-before-planning-delivery` | Adapted (plugin named, standard fallback) | `SKILL.md` | None |
| Map and ticket record structures, claiming, frontier, answer on resolution | `DECISION-RECORDS.md` | Relocated | `references/DECISION-RECORDS.md` | None |
| Ticket types (Research, Prototype, Grilling, Prerequisite); HITL never answered by agent; never record a credential | `SKILL.md#ticket-types` | Preserved / Adapted (skill names instead of links; grilling fallback to the copied technique) | `SKILL.md`, `references/grilling.md` | Restored `---` separator in copy |
| Fog of war, Not yet specified, Out of scope rules | `SKILL.md` | Preserved | `SKILL.md` | None |
| Chart the map, steps 1–6 | `SKILL.md#chart-the-map` | Preserved (step 1 adapted with grilling fallback) | `SKILL.md` | None |
| Work through the map, steps 1–5 | `SKILL.md#work-through-the-map` | Preserved | `SKILL.md` | None |
| Handoff for resumption | step 5 → `handoff/SKILL.md` | Adapted | `SKILL.md` step 5 | Restored the relevant skill for the next action and current or next owner |
| Reopen: link evidence, preserve reasoning, mark under reconsideration, revisit dependents, update proposal | `SKILL.md#reopen-a-decision` | Preserved | `SKILL.md` | None |
| Reopen when delivery started: requirements change (trace, rescope, reassess evidence) and child invalidated (reopen with links) | `git-lifecycle.md#when-work-changes` | Adapted | `SKILL.md` | None |
| Reassess dependent work and parent acceptance against the new state | `git-lifecycle.md#when-work-changes` (child reverted or invalidated) | Removed | `SKILL.md#reopen-a-decision` | Restored (recursive integration invariant) |
| Shared interface change: record contract change, compatibility/migration plan, rerun contract and integration checks | `git-lifecycle.md#when-work-changes` | Removed | `SKILL.md#reopen-a-decision` | Restored (shared contract invariant) |
| Evidence validity: determine what changed invalidates, justify retained evidence, refresh checks before acceptance | `git-lifecycle.md` → `verification.md#evidence-validity` | Removed (reduced to "prior evidence reassessed") | `SKILL.md#reopen-a-decision` | Restored in short form |
| Current-state changes after reopen follow the documentation model | `documentation-model.md` | Adapted; requirement-ID and superseded-ADR rules were lost | `SKILL.md#reopen-a-decision` | Restored requirement ID keep/retire, superseded ADR retention and no ADR ID reuse |

Counts: Preserved 7, Relocated 1, Adapted 5, Removed 3 (all restored; plus the handoff and documentation-model detail restored within Adapted rows), Introduced 0.

#### research

| Instruction | 0.6.0 source | Classification | 0.7.0 location | Action |
| --- | --- | --- | --- | --- |
| State question and decision; direct or delegated research when authorised | `SKILL.md` | Preserved | `SKILL.md` | None |
| Primary sources, citation with version, fact/inference/unknown, conditional conclusions | `SKILL.md` steps 1–2 | Preserved | `SKILL.md` | None |
| Record on decision record (with sources and disposition; link assets) | `SKILL.md` step 3, `DECISION-RECORDS.md#tickets` | Adapted | `SKILL.md` step 3 | None |
| Proposals and current-state changes per documentation model | `documentation-model.md` | Adapted (update proposal against baseline; current-state via change request) | `SKILL.md` step 3 | None |
| Return answer when no tracker item | `SKILL.md` | Preserved | `SKILL.md` | None |

Counts: Preserved 3, Relocated 0, Adapted 2, Removed 0, Introduced 0.

#### prototype

| Instruction | 0.6.0 source | Classification | 0.7.0 location | Action |
| --- | --- | --- | --- | --- |
| Throwaway code answering a question; distinguishing observation; evaluator; isolated checkout | `SKILL.md` | Preserved | `SKILL.md` | None |
| Branch choice and default | `SKILL.md#pick-a-branch` | Preserved | `SKILL.md` | None |
| LOGIC and UI procedures | `LOGIC.md`, `UI.md` | Relocated (only back-links changed) | `references/LOGIC.md`, `references/UI.md` | None |
| Rules 1–5 | `SKILL.md` | Preserved | `SKILL.md` | None |
| Rule 6 capture on decision record or proposal; retain artefact | `SKILL.md` rule 6 | Adapted | `SKILL.md` | None |
| Hand to `specify` or `implement` through the Git lifecycle | `SKILL.md` rule 6, `git-lifecycle.md` | Adapted (plugins named, inputs listed, "reviewed change request", fallback) | `SKILL.md` | None |

Counts: Preserved 3, Relocated 1, Adapted 2, Removed 0, Introduced 0.

#### diagnosing-bugs

| Instruction | 0.6.0 source | Classification | 0.7.0 location | Action |
| --- | --- | --- | --- | --- |
| Discover domain documentation | `documentation-model.md#discover-domain-documentation` | Adapted (rule inlined) | `SKILL.md` | None |
| Redact; Phases 1–4; Phase 5 seam rules and test-first fix; Phase 6 checklist | `SKILL.md` | Preserved | `SKILL.md` | None |
| HITL loop template | `scripts/hitl-loop.template.sh` | Preserved (identical) | same | None |
| Diagnosis-only handoff; fix only when authorised | `SKILL.md#phase-5` | Preserved | `SKILL.md` | None |
| Tracked changes via `implement` and Git lifecycle | `SKILL.md#phase-5`, `git-lifecycle.md` | Adapted (hand to `implement` with listed inputs, or follow `references/tracked-fix.md`) | `SKILL.md`, `references/tracked-fix.md` | None |
| Establish execution (worktree, branch from receiving branch, read refs, resume) | `git-lifecycle.md#establish-execution` | Relocated | `references/tracked-fix.md` | None |
| Remove worktrees/branches only after checking unpublished work, dependents and historical records | `git-lifecycle.md#establish-execution` | Removed | `references/tracked-fix.md` | Restored |
| Change request essentials: work, head, receiving branch, change, developer evidence; open checks and risks | `templates/delivery/change-request.md` via `git-lifecycle.md#submit-accept-and-close` | Removed in part (only work, receiving branch, evidence kept) | `references/tracked-fix.md` | Restored head, change and scope limits, open checks and merge risks |
| Author hands off at submission; receiving owner accepts and merges; author does not close | `git-lifecycle.md#submit-accept-and-close` | Adapted | `references/tracked-fix.md` | None |
| Defect record structure | `templates/work/work-item.md#defect` | Relocated | `assets/work-item.md` (identical to 0.6.0 and to other producer copies) | None |

Counts: Preserved 4, Relocated 3, Adapted 3, Removed 2 (both restored), Introduced 0. `tracked-fix.md` is a fallback adaptation of the 0.6.0 Git lifecycle link, not a new capability.

#### to-questionnaire

| Instruction | 0.6.0 source | Classification | 0.7.0 location | Action |
| --- | --- | --- | --- | --- |
| Grill the send; steps 1–3; save location; document structure and template | `SKILL.md` | Preserved | `SKILL.md` | None |
| Link from decision record when authorised | `SKILL.md` step 3 | Adapted (link removed, meaning same) | `SKILL.md` | None |

Counts: Preserved 1, Relocated 0, Adapted 1, Removed 0, Introduced 0.

#### Shared files and assets

- `references/grilling.md` exists in `grill-me`, `grill-with-docs` and `wayfinder`. All three edited identically; they remain byte-identical.
- `references/records.md`, `references/DECISION-RECORDS.md`, `references/tracked-fix.md`: no same-named copies in other plugins.
- No asset changes. `assets/work-item.md` and `assets/proposed-specification.md` are identical to their 0.6.0 templates.

### engineering-design audit (0.6.0 → 0.7.0)

Skills: `specify`, `design-domains`, `improve-codebase-architecture`.
Candidate: `plugins/engineering-design/skills/<skill>/`. Baseline: ``v0.6.0`:plugins/engineering/`.
Tests after edits: `python3 -B -m unittest discover -s tests/engineering` → `Ran 14 tests … OK (skipped=5)`.

#### specify

| Instruction (short) | 0.6.0 source | Classification | 0.7.0 location | Action |
| --- | --- | --- | --- | --- |
| Step 1: read request, issues, requirements, code; pin baseline; separate outcome, source, solutions, assumptions; identify affected work and obligations | specify/SKILL.md step 1 | Preserved | SKILL.md step 1 | None |
| Requirements reasoning checks (obligation, traceability, Example Mapping, typical and boundary case, conflicting interpretation, permissions/retries/recovery, measurable quality requirements, open thresholds with owner, design freedom) | references/work-model.md#requirements-reasoning | Relocated (verbatim) | references/requirements-reasoning.md | None |
| Conflicting interpretation, normal and boundary case, resolve ambiguity with decision owner, record remaining decisions with owner, scope and what must wait | specify/SKILL.md step 2 | Preserved | SKILL.md step 2 | None |
| Agree public seam and who verifies combined behaviour (choose a seam: smallest public seam, independent expected-result source, consumer interaction for shared contract, record agreement) | tdd/TEST-DESIGN.md#choose-a-seam | Relocated (verbatim, plus one scoping line) | references/requirements-reasoning.md#choose-a-test-seam | None |
| Transition to design-domains for unsettled boundaries or contracts | specify/SKILL.md step 2 (link to design-domains) | Adapted, but non-standard: no plugin, no inputs, fallback "record them as open decisions with their owner" | SKILL.md step 2 | Corrected to the 0.7.0 transition form: names `engineering-design`, gives baseline revision, affected requirements and scenarios, open decision; ends "If that skill is unavailable, return the handoff for a separate session." |
| Security guidance (trust boundary, permission, sensitive data) | design-domains/SECURITY.md | Relocated (byte-identical copy) | references/SECURITY.md | None |
| Operational guidance (deployment, failure, recovery, service levels; unverified criteria without evidence) | design-domains/OPERATIONS.md | Relocated (byte-identical copy) | references/OPERATIONS.md | None |
| Persist proposal in tracker or durable artefact; give later sessions baseline, sources, requirements, constraints, scope, criteria, open decisions; update on change; move accepted content to canonical home and remove obsolete artefacts | references/documentation-model.md#proposed-specification | Relocated (verbatim) | references/proposal-records.md | None |
| Proposed specification template | templates/requirements/proposed-specification.md | Relocated (byte-identical) | assets/proposed-specification.md | None |
| Step 3: domain discovery and proposal location, account for changed and preserved behaviour, return location and next activity | specify/SKILL.md step 3 | Preserved | SKILL.md step 3 | None |

Counts: Preserved 3, Relocated 6, Adapted 1 (corrected), Removed 0, Introduced 0 (the non-standard fallback was replaced, not kept).

#### design-domains

| Instruction (short) | 0.6.0 source | Classification | 0.7.0 location | Action |
| --- | --- | --- | --- | --- |
| Steps 1–4 and the closing pointers (trace operation, failure, change; compare boundaries; invariants; contract walk-through; per-domain and combined checks; record dependencies before parallel work; domain definition linked to proposal) | design-domains/SKILL.md | Preserved (links retargeted) | SKILL.md | None |
| Domain definition, module design vocabulary, boundary decisions and boundary test table, cognitive-load signals | references/domain-model.md (intro, #module-design-vocabulary, #boundary-decisions) | Relocated (verbatim) | references/domain-design.md | None |
| Interface contracts; revise contract explicitly when implementation reveals a design issue | references/domain-model.md#interface-contracts | Relocated (verbatim) | references/domain-design.md#interface-contracts | None |
| Revisit affected work when a shared interface changes (record change and migration plan, notify via tracker, resolve blockers, update branches, rerun contract and integration checks) | git-lifecycle.md#when-work-changes (shared interface row), linked from domain-model | Adapted (rule stated in place of link; meaning unchanged) | references/domain-design.md#interface-contracts | None |
| Choose a test seam | tdd/TEST-DESIGN.md#choose-a-seam | Relocated (verbatim) | references/domain-design.md#choose-a-test-seam | None |
| Domain documentation (discoverable near code, durable only) | domain-model.md#domain-documentation | Relocated | references/design-records.md#domain-documentation | None |
| Discover domain documentation (issue links, map, glossary, requirements, contracts, ADRs at revision; flag uncertainty when a record is missing) | documentation-model.md#discover-domain-documentation (whole model linked from step 4) | Removed | references/design-records.md (restored) | Restored verbatim |
| Proposal → canonical home; authoritative when merged; repository conventions; root map; no parallel trees; glossary entries | documentation-model.md (#authoritative-records, #proposed-specification, #current-state-documentation) | Relocated / Adapted | references/design-records.md#proposal-and-current-state | None |
| Requirement identity (keep on amend, retire, never reuse; current docs without change narrative) | documentation-model.md#current-state-documentation para 2 | Removed | references/design-records.md (restored) | Restored verbatim |
| Engineering obligations table (authoritative home per obligation; link governing record from delivery work) | documentation-model.md#engineering-obligations | Removed | references/design-records.md (restored) | Restored verbatim |
| ADR significance check; concise ADR; keep superseded ADRs; immutable revision and former path before removal; never reuse IDs | documentation-model.md#architectural-decisions-and-history, #when-an-adr-helps | Relocated (verbatim) | references/design-records.md#architectural-decisions; also assets/glossary-and-adr.md | None |
| Retrieve a retired record (last reachable revision, `git show`, preserve durable ref before squash/rebase cleanup, verify from fresh fetch) | documentation-model.md#retrieve-a-retired-record | Removed | references/design-records.md (restored) | Restored verbatim (priority invariant: historical documentation and ADR retrieval) |
| Choose the document's purpose (tutorial, how-to, reference, explanation) | documentation-model.md#choose-the-documents-purpose | Removed, judged not material | — | Not restored: design-domains writes reference records from fixed templates |
| Code comments explain constraints or intent | documentation-model.md#current-state-documentation | Removed, judged not material | — | Not restored: implementation activity, not design-domains |
| QUALITY-CHECKS, SECURITY, OPERATIONS | design-domains/*.md | Relocated (byte-identical) | references/ | None |
| DEEPENING, DESIGN-IT-TWICE, DOMAIN-LANGUAGE | design-domains/*.md | Relocated (only link targets changed) | references/ | None |
| Domain and interface template | templates/architecture/domain-and-interface.md | Relocated (byte-identical) | assets/domain-and-interface.md | None |
| Glossary and ADR template; significance check | templates/architecture/glossary-and-adr.md | Adapted (link to significance check replaced by the check's text) | assets/glossary-and-adr.md | None |

Counts: Preserved 1, Relocated 10, Adapted 3, Removed 6 (4 restored, 2 judged not material), Introduced 0.

#### improve-codebase-architecture

| Instruction (short) | 0.6.0 source | Classification | 0.7.0 location | Action |
| --- | --- | --- | --- | --- |
| Purpose; Explore (YAGNI scope, history hot spots, friction questions, deletion test); Rank candidates (evidence, comparison, invariants, strong/worth exploring/speculative, recommend first); flag ADR conflicts; optional HTML report outside the checkout | improve-codebase-architecture/SKILL.md | Preserved (links retargeted) | SKILL.md | None |
| Module design vocabulary and boundary decisions | domain-model.md#boundary-decisions (+ vocabulary via DEEPENING) | Relocated (verbatim) | references/domain-boundaries.md | None |
| Find applicable glossary and ADRs | documentation-model.md#discover-domain-documentation | Relocated (verbatim, renamed section) | references/domain-boundaries.md#domain-documentation | None |
| Deepening techniques, deletion test, quality checks, HTML report | design-domains/DEEPENING.md, QUALITY-CHECKS.md; HTML-REPORT.md | Relocated (copies; DEEPENING differs only in link target) | references/ | None |
| Transition to grill-with-docs | SKILL.md §3 | Adapted (standard transition form with inputs and fallback) | SKILL.md §3 | None |
| Transition to design-domains | SKILL.md §3 | Adapted, incomplete: no plugin, inputs or fallback | SKILL.md §3 | Corrected to the standard form with inputs and fallback sentence |
| Capture proposal with scope, evidence, linked decisions; suggest ADR | SKILL.md §3 + proposed-specification template | Preserved / Relocated (template byte-identical) | SKILL.md §3, assets/proposed-specification.md | None |
| Track implementation separately "through the work model" | SKILL.md §3 → references/work-model.md | Adapted ("as delivery work items in the configured tracker, linked to the proposal") | SKILL.md §3 | None; obligation (separate tracking, not implemented here) is unchanged. See uncertainty note |

Counts: Preserved 2, Relocated 3, Adapted 3 (1 corrected), Removed 0, Introduced 0.

#### Duplicated references (`find plugins -path '*/references/*'`, `cmp`)

| Reference | Copies | Result | Judgement |
| --- | --- | --- | --- |
| SECURITY.md | specify, design-domains | Byte-identical | Complete reuse. Correct. |
| OPERATIONS.md | specify, design-domains | Byte-identical | Complete reuse. Correct. |
| QUALITY-CHECKS.md | design-domains, improve-codebase-architecture | Byte-identical | Complete reuse. Correct. |
| DEEPENING.md | design-domains, improve-codebase-architecture | Differ at line 3 only: vocabulary link points to `domain-design.md` vs `domain-boundaries.md` | Deliberate adaptation forced by each skill's own reference name. Content is otherwise reuse. Could become byte-identical if both skills used the same reference filename for the module design vocabulary; not required. |
| requirements-reasoning.md | specify (engineering-design), define-stories (engineering-planning) | Shared first section identical; specify adds "Choose a test seam", define-stories adds "Requirement identity" | Deliberate skill-specific adaptation. Each skill carries the 0.6.0 material it linked to. |
| developer-testing.md | implement, tdd (engineering-delivery) | implement adds "Developer evidence" section | Deliberate adaptation (not my plugin; not edited). |
| git-lifecycle.md | implement, manage-workstream (engineering-delivery), setup-engineering (engineering-core) | Different titles and section sets per role (author, workstream, setup) | Deliberate adaptation (not my plugin; not edited). All three were being modified by other auditors during this audit. |
| grilling.md | grill-me, grill-with-docs, wayfinder (engineering-discovery) | Byte-identical (all three changed in step by another auditor during this audit) | Complete reuse. |
| staged-changes.md | plan-epics, plan-features, plan-tasks (engineering-planning) | Byte-identical | Complete reuse. |

Assets: `proposed-specification.md` is byte-identical across specify, improve-codebase-architecture and grill-with-docs; `domain-and-interface.md` and `glossary-and-adr.md` have one copy each (design-domains). No asset was edited.

#### Uncertain judgements

- Restoring requirement identity and the engineering obligations table to design-domains: the 0.6.0 skill linked the whole documentation model "for agreed ADRs and current-state changes", so they applied, but design-domains rarely edits requirements. Restored because they change where obligations and identifiers are recorded.
- "Choose the document's purpose" and the code-comments sentence were not restored; judged outside design-domains' activity.
- improve-codebase-architecture's "Track implementation separately through the work model" now names tracker work items but no longer points to proportionate planning or domain-bounded Tasks. The skill itself never planned the implementation, so I left it. If the owner wants the planning route explicit, add a transition to the Engineering Planning skills.

### engineering-planning: 0.7.0 semantic regression audit

Candidate: `plugins/engineering-planning/skills/` at `e012eb4`. Baseline: ``v0.6.0`:plugins/engineering/`.

Only one file changed: `plan-tasks/references/decomposition.md`. No assets changed. `decomposition.md` has no copy in any other skill. Tests: `python3 -B -m unittest discover -s tests/engineering` passed (14 tests, 5 skipped).

Abbreviations: WM = `references/work-model.md`, DM = `references/domain-model.md`, GL = `references/git-lifecycle.md`, WI = `templates/work/work-item.md`, PR = `references/principles.md` (0.6.0 dist copy).

#### plan-tasks

0.6.0 applicable material: SKILL.md; `skills/tdd/TEST-DESIGN.md#choose-a-seam`; WM#decomposition (this links DM and GL); WM#staged-changes; GL#parent-integration; WI#task; the `design-domains` transition. The owner's report was correct. WM#decomposition step 2 said "Inspect the domain model" (linked to `domain-model.md`). The domain model was the only place that defined what "one domain" means for sizing a Task, and how to assess whether a domain is small enough for a session to understand and verify. 0.7.0 reduced this to "Inspect the repository's domain boundaries and contracts", with no definition or sizing signals.

| Instruction | 0.6.0 source | Classification | 0.7.0 location | Action |
| --- | --- | --- | --- | --- |
| Steps 1–3 of SKILL.md (read inputs, sketch change and smallest runnable check, actual commands, prerequisites, revise split) | SKILL.md step 1 | Preserved | SKILL.md step 1 | None |
| Choose a test seam (criterion, smallest public seam, independent expected-result source, shared-contract consumer interaction) | TEST-DESIGN.md#choose-a-seam | Relocated (verbatim) | references/choose-a-seam.md | None |
| Trace edits and writes, ownership before work, supported overlap, unresolved decisions with owners, separate runnable preparation | SKILL.md step 2 | Preserved | SKILL.md step 2 | None |
| Settle shared contracts with design-domains | SKILL.md step 2 | Adapted (named skill and plugin, inputs, fallback sentence) | SKILL.md step 2 | None. Runnable preparation is still separated from dependent implementation, so a missing destination does not let work progress early. |
| Task completion target: a discrete change or verification activity, complete when the scoped change or evidence meets the issue criteria | WM#delivery-levels (Task row) | **Removed** (the sibling skills had their level definitions inlined; plan-tasks did not) | references/decomposition.md (intro) | Restored |
| Domain definition: persistent unit, coherent purpose, bounded responsibilities, public contracts; module/package/library/subsystem/capability; vertical or horizontal; nested; deep modules; **a session can understand and verify a domain without loading most of the application** | DM (intro), reached through WM#decomposition step 2 | **Removed** | references/decomposition.md#domains-and-task-size | Restored verbatim |
| Inspect code, tests, callers, terminology; ownership, exclusions, dependencies, change spread; **keep an application-sized outcome decomposable into smaller domains** | DM#boundary-decisions | **Removed** | references/decomposition.md#domains-and-task-size | Restored (I left out "choose boundaries that localise change…" because choosing boundaries is design-domains work) |
| Cognitive-load sizing signals (stories, responsibility breadth, interface complexity, fan-out, code and tests for ordinary work); project thresholds as prompts; reason for retaining, splitting or deepening | DM#boundary-decisions | **Removed** | references/decomposition.md#domains-and-task-size | Restored verbatim |
| Decomposition steps 1, 3–5: parent verification point; one domain or technical package per ordinary implementation Task; meaningful result testable within the boundary; split across domains, contracts first, combined verification point; shared-resource checks; stop and group rules | WM#decomposition | Relocated | references/decomposition.md#decomposition-and-shared-resources | Step 2 now links to the restored domain section |
| "Use a Feature for a cohesive delivery increment…" | WM#decomposition step 2 | Relocated to plan-features (applies to Features, not Tasks) | plan-features SKILL.md step 2 | None |
| Integration and verification as Tasks; parent may have intermediate items and direct Tasks | WM#decomposition, WM#delivery-levels | Relocated | references/decomposition.md | None |
| Traceability for substantial or parallel delivery; justified exclusion or blocked dependent work | WM#decomposition | Relocated | references/decomposition.md#traceability | None |
| Receiving branch: root uses default; child uses parent branch; parent branch reachable first | GL#establish-execution (via WI#task) | Adapted | references/decomposition.md#receiving-branch | None |
| Parent integration: progressive acceptance in dependency order, batch reconciliation, parent change request to its own receiving branch; integration implementation Task rules | GL#parent-integration | Relocated | references/decomposition.md#parent-integration | None |
| "The parent branch is the base for subsequent work." | GL#parent-integration | **Removed** | references/decomposition.md#parent-integration | Restored |
| Prefactor; expand, migrate, contract; phase dependency on outcome; interface compatibility record | WM#staged-changes and interface-contract template | Relocated (interface record link adapted into the compatibility rule) | references/staged-changes.md | None |
| Task record: owned scope, prerequisites, expected evidence, receiving branch or examined state, shared resources, start readiness | WI#task | Relocated (byte-identical asset) | assets/work-item.md#task | None |
| Step 3: start-from-inputs check, verification point, trace both ways, change request vs findings hand-off | SKILL.md step 3 | Preserved | SKILL.md step 3 | None |

Counts: Preserved 3, Relocated 9, Adapted 2, Removed 4 (all restored), Introduced 0.

#### plan-epics

| Instruction | 0.6.0 source | Classification | 0.7.0 location | Action |
| --- | --- | --- | --- | --- |
| Use the proposed specification and architecture to find measurable increments; who evaluates; evidence | SKILL.md step 1, proposed-specification template | Adapted (link replaced by a list of the template's sections) | SKILL.md step 1 | None. The "Testing decisions" sub-field is not named, but it falls under acceptance criteria. Minor. |
| Sequence by dependency and uncertainty; smallest verifiable increment early; effort bound; transition and recovery acceptance points; skip the Epic level | SKILL.md step 2 | Preserved | SKILL.md step 2 | None |
| Staged changes | WM#staged-changes | Relocated | references/staged-changes.md | None |
| Epic definition and completion target | WM#delivery-levels | Adapted (inlined) | SKILL.md step 2 | None |
| Record the Epic using the work model: definition of done, prerequisites, independently actionable work, evidence | SKILL.md step 3, WI#epic | Preserved / relocated asset | SKILL.md step 3, assets/work-item.md#epic | None |
| Optional hierarchy ("skip levels that add no useful decision or boundary") | WM#delivery-levels | Adapted | SKILL.md step 3 | None |
| Handoff readiness (another session can locate inputs, act, demonstrate success) | WM#issue-handoff | Adapted | SKILL.md step 3 | None |
| Tracker capability fallbacks (identity, parent, dependencies with required outcome) | WM#work-tracking-capabilities | Adapted (covered by the asset's Parent and Prerequisites fields and its "native fields or linked documents" rule) | assets/work-item.md | None |

Counts: Preserved 2, Relocated 1, Adapted 5, Removed 0, Introduced 0.

#### plan-features

| Instruction | 0.6.0 source | Classification | 0.7.0 location | Action |
| --- | --- | --- | --- | --- |
| Trace scenarios to domains and interface contracts; contract owner, consumers, behaviour, verification, compatibility | SKILL.md step 1, interface-contract template | Adapted (contract essentials inlined) | SKILL.md step 1 | None |
| Use design-domains if ownership or a contract is unsettled | SKILL.md step 1 | Adapted (named skill and plugin, inputs, "resume when the boundary is recorded", fallback sentence) | SKILL.md step 1 | None. "Resume when recorded" is the minimum needed to stop early progression. |
| Staged changes when compatibility drives increments | WM#staged-changes | Relocated | references/staged-changes.md | None |
| Compare splits; keep related rules together; independent acceptance; fewer cross-Feature dependencies | SKILL.md step 2 | Preserved | SKILL.md step 2 | None |
| "Use the work model to assess whether direct Stories or Tasks suffice" | SKILL.md step 2, WM#delivery-levels and #decomposition | Adapted (Feature definition and the skip-level rule inlined) | SKILL.md step 2 | None |
| Record the Feature: behaviour, scope, cross-domain agreements, prerequisites, integration-point proof | SKILL.md step 3, WI#feature | Preserved / relocated asset | SKILL.md step 3, assets/work-item.md#feature | None |

Counts: Preserved 2, Relocated 1, Adapted 3, Removed 0, Introduced 0.

#### define-stories

| Instruction | 0.6.0 source | Classification | 0.7.0 location | Action |
| --- | --- | --- | --- | --- |
| Step 1 (find current requirements, identities, owners, actor and need, user-story form) | SKILL.md step 1 | Preserved | SKILL.md step 1 | None |
| Requirements reasoning checks (3 steps, verbatim) | WM#requirements-reasoning | Relocated | references/requirements-reasoning.md | None |
| Step 2 (group, link, examples, conflicting interpretation, decision owner) | SKILL.md step 2 | Preserved | SKILL.md step 2 | None |
| Story completion target | WM#delivery-levels | Adapted (inlined) | SKILL.md step 3 | None |
| Requirement identity rules | documentation-model#current-state-documentation | Relocated ("An issue records" changed to "The Story records"; same meaning) | references/requirements-reasoning.md#requirement-identity | None |
| Story record and requirements structures | WI#story, current-requirements template | Relocated (byte-identical assets) | assets/ | None |

Counts: Preserved 2, Relocated 3, Adapted 1, Removed 0, Introduced 0.

#### Invariant checks

- Proportionate planning and optional hierarchy: kept in all four skills.
- Domain-bounded Tasks and independently verifiable outcomes, including domain sizing: was broken in plan-tasks and is now restored.
- Shared contracts and shared-file ownership: kept (plan-tasks step 2, decomposition step 4).
- Escalation of unresolved requirements: kept (decision owners; dependent work stays blocked).
- Recursive integration: kept, and the parent-branch base sentence is restored.
- Provider and harness independence: no slash commands; all links stay inside each skill directory.

### Engineering Delivery (`engineering-delivery`) — 0.7.0 semantic regression audit

Baseline: ``v0.6.0`:plugins/engineering` (skills, `references/`, `templates/`).
Candidate: `plugins/engineering-delivery/skills/{manage-workstream,implement,tdd}` at `e012eb4`, plus the edits below.
Abbreviations: GL = `references/git-lifecycle.md`, VER = `references/verification.md`, WM = `references/work-model.md`, DOM = `references/domain-model.md`, DOC = `references/documentation-model.md`, T/ = `templates/`.

Templates copied into `assets/` (`handoff-and-integration.md`, `change-request.md`) are byte-identical to the 0.6.0 templates. `tdd/references/{tests,mocking,TEST-DESIGN}.md` are byte-identical to the 0.6.0 skill files.

#### manage-workstream

| Instruction | 0.6.0 source | Classification | 0.7.0 location | Action |
| --- | --- | --- | --- | --- |
| Opening: tracked parent or spec; one assignment owner; claims give no atomic locking; settle ownership before assigning | SKILL.md intro | Preserved | SKILL.md intro | None |
| Reconstruct state from records and Git refs; corroborate ownership when resuming | SKILL.md#reconstruct-the-state | Preserved | SKILL.md | None |
| State table rows: Ready and unowned, Owned, Blocked (incl. disposition of closed blockers) | SKILL.md table | Preserved | SKILL.md table | None |
| Route change request to independent code review and verification with issue, head, receiving state, criteria | SKILL.md table | Adapted (named skills in `engineering-assurance`; same inputs) | SKILL.md table | None |
| Acceptance via integrate, or as receiving owner if authorised; confirm merge and disposition before dependency satisfied | SKILL.md table | Adapted (handoff inputs now listed) | SKILL.md table | None |
| Merged with tracker update outstanding → integrate recovers | SKILL.md table | Adapted (hands over merge reference and intended disposition) | SKILL.md table | None |
| Parent consolidation and combined failure: record failing revision, route defects to authors, remediation Task from failing parent, rerun checks | SKILL.md table; GL#when-work-changes | Adapted | SKILL.md table; references/git-lifecycle.md#when-work-changes | None |
| Evidence validity when head, base, contract or criterion changes; fresh assessment if applicability unknown | VER#evidence-validity | Adapted (manager subset; evidence-recording detail stays with verify) | references/coordination.md#evidence-validity | None |
| Shared-file ownership: compare edits and generated writes; config, lockfiles, schemas, migrations, test infra, generated artefacts, composition, shared docs; assign owner or sequence; record who starts, what blockers supply, safe merge order | WM#decomposition step 4 | Relocated | references/coordination.md#overlaps-and-shared-prerequisites | None |
| One domain per ordinary Task; settle shared contracts first | WM#decomposition step 3 | Adapted | references/coordination.md#overlaps-and-shared-prerequisites | None |
| Specify where the combined result will be verified when splitting across domains | WM#decomposition step 3 | Removed | references/coordination.md#overlaps-and-shared-prerequisites | Restored |
| Resolve conflicting requirement or contract versions; assign missing work or evidence, record justified exclusion, or leave dependent work blocked | WM#decomposition (traceability paragraph) | Removed | references/coordination.md#overlaps-and-shared-prerequisites | Restored (0.6.0 wording) |
| Assignment readiness inputs (outcome, scope, criteria, requirements, prerequisites, receiving branch, evidence; examined state for evidence-only) | T/work/work-item.md#task | Adapted (inputs stated instead of linking the template) | references/coordination.md#assignment-readiness | None |
| Prerequisite satisfied only when its outcome is usable; deployment or compatibility observation needs more than a merge | WM#work-tracking-capabilities; WM#staged-changes | Relocated | references/coordination.md#assignment-readiness | None |
| Tracking capability table and fallbacks; one assignment owner; shared local records | WM#work-tracking-capabilities | Relocated | references/coordination.md#tracking-and-ownership | None |
| Claim recorded only after authorised assignment; proposed assignment remains unclaimed | SKILL.md step 1 | Preserved | SKILL.md step 1 | None |
| Handoff structure; manual, delegated and resumed modes; mark failed dispatch | SKILL.md step 2; T/delivery/handoff-and-integration.md | Preserved | SKILL.md step 2; assets/handoff-and-integration.md | None |
| Git branch bases, reachable parent branch, progressive integration | GL#establish-execution | Relocated | references/git-lifecycle.md#execution-and-branch-bases | None |
| Submit, accept and close: independent review and verification before acceptance; confirm actual merge before disposition | GL#submit-accept-and-close steps 1–3 | Adapted (condensed; obligations kept) | references/git-lifecycle.md#submit-accept-and-close | None |
| Recovery from interrupted tracker update: link merge and acceptance, recover intended disposition, use landed revision for squash or rebase, check current tracker state, complete only the outstanding update | GL#submit-accept-and-close step 4 | Removed (only a one-line summary remained; landed revision and tracker-state check lost) | references/git-lifecycle.md step 4 | Restored (0.6.0 wording) |
| Parent integration; integration Task; routine conflicts on child branch | GL#parent-integration | Relocated | references/git-lifecycle.md#parent-integration | None |
| When work changes table (base advances, interface change incl. tracker notification, requirement change, parent failure, revert or invalidation) | GL#when-work-changes | Adapted ("Ensure ... recorded" for the manager role) | references/git-lifecycle.md#when-work-changes | None |
| Evidence-only work closure by responsible owner | GL#evidence-only-work | Relocated | references/git-lifecycle.md#evidence-only-work | None |
| End condition; persist material handoffs | SKILL.md step 4 | Preserved | SKILL.md step 4 | None |
| "If a destination skill is unavailable, return the handoff for a separate session." | (none) | Introduced (standard fallback) | SKILL.md step 4 | Kept (minimum for independent execution) |

Assurance-absent check: acceptance stays gated. The acceptance row needs "current findings and evidence". `references/git-lifecycle.md` step 2 needs independent review and verification and a recorded acceptance decision. A dependency counts as satisfied only after merge and disposition are confirmed. If `engineering-assurance` is absent, the handoff is returned and the change request stays in its "ready for assurance" state. No premature acceptance path found.

#### implement

| Instruction | 0.6.0 source | Classification | 0.7.0 location | Action |
| --- | --- | --- | --- | --- |
| Step 1: resolve work item; check actionable Task inputs; open proposal section; confirm receiving branch; resolve only missing inputs that affect the work | SKILL.md step 1; T/work/work-item.md#task | Adapted (inputs stated in reference) | SKILL.md step 1; references/task-inputs.md | None |
| Defect: observed and expected behaviour essential; expected result needs a source; unresolved → return to owner; record missing information that blocks action | T/work/work-item.md#defect | Relocated | references/task-inputs.md#defect-work | None |
| Evidence-only work → verify or code-review, evidence-only handoff | SKILL.md step 1; GL#evidence-only-work | Adapted (named skills in `engineering-assurance`, handoff inputs, fallback) | SKILL.md step 1; references/git-lifecycle.md#evidence-only-work | None |
| Worktree and branch base; resume existing branch after checking pending changes and other authors | GL#establish-execution | Relocated | references/git-lifecycle.md#establish-execution | None |
| Remove worktree or branch only after checking required historical records (with the rules for superseded ADRs and preserving retired revisions in a durable ref) | GL#establish-execution → DOC#architectural-decisions-and-history | Removed (term kept, rules it pointed to dropped) | references/current-documentation.md#historical-records | Restored (0.6.0 wording, linked from git-lifecycle) |
| Test-first: targeted check at agreed seam fails for expected reason before editing | SKILL.md step 2 | Preserved | SKILL.md step 2 | None |
| Developer testing loop | VER#developer-testing-loop | Relocated (identical text) | references/developer-testing.md#developer-testing-loop | None |
| Step 3: confirm expected results and business rules; unstated rule → keep failing check, leave behaviour unchanged, return to requirements or decision owner; public interface decisions to domain design owner; scope to parent owner; resume when decision recorded | SKILL.md step 3 | Preserved (verbatim) | SKILL.md step 3 | None |
| Shared interface changes: author routes contract change to its owner; updates branch and reruns contract and integration checks once contract and compatibility plan are recorded | GL#when-work-changes (role-neutral "Record the contract change ...") | Adapted (author's view; consistent with step 3 routing to the domain design owner) | references/git-lifecycle.md#when-work-changes | None |
| Requirements change: return to proposal or issue owner; resume against rescoped work; reassess evidence | GL#when-work-changes | Adapted (author's view; consistent with step 3) | references/git-lifecycle.md#when-work-changes | None |
| Step 4: reconcile code, tests, current docs; compare paths with scope; route shared-file or cross-domain changes to parent owner | SKILL.md step 4 | Preserved | SKILL.md step 4 | None |
| Current documentation: canonical homes, requirement identifiers, no change narrative, comments; discover records and flag uncertainty | DOC#current-state-documentation, #discover-domain-documentation | Adapted | references/current-documentation.md | None |
| Move accepted proposal content to canonical home through the change request; remove obsolete development artefacts | DOC#proposed-specification | Removed | references/current-documentation.md | Restored |
| Glossary entries include familiar words used in a precise way | DOC#current-state-documentation | Removed (qualifier dropped) | references/current-documentation.md | Restored |
| Step 5: submit change request; hand off at submission; resume on remediation | SKILL.md step 5; GL#submit-accept-and-close step 1; T/delivery/change-request.md | Adapted (adds "for independent review and verification", matching GL step 2) | SKILL.md step 5; references/git-lifecycle.md#submit; assets/change-request.md | None |
| Developer evidence: examined commit, receiving revision, environment, check, result; criteria pass/fail/unchecked; refresh after head, base, contract or requirement changes | VER#evidence-validity (reached via GL) | Adapted (author subset) | references/developer-testing.md#developer-evidence | None |
| Standard fallback for unavailable verify or code-review | (none) | Introduced (standard fallback) | SKILL.md step 1 | Kept |

#### tdd

| Instruction | 0.6.0 source | Classification | 0.7.0 location | Action |
| --- | --- | --- | --- | --- |
| Find domain glossary and ADRs; use domain language | SKILL.md; DOC#discover-domain-documentation | Adapted (rule stated inline) | SKILL.md | None |
| What a good test is; tests.md, mocking.md | SKILL.md; tests.md; mocking.md | Preserved / Relocated (identical files) | SKILL.md; references/ | None |
| Choose the seam first; resolve a genuine interface decision with the responsible owner before changing the contract | SKILL.md#seams | Preserved (verbatim) | SKILL.md#seams | None |
| Test design: independent source of expected result; shared-contract coordination; negative control | TEST-DESIGN.md | Relocated (identical) | references/TEST-DESIGN.md | None |
| Interface shape in question → design-domains and interface contract guidance | SKILL.md#seams; DOM#interface-contracts | Adapted (named skill in `engineering-design`, handoff inputs, fallback) | SKILL.md#seams; references/interface-contracts.md | None |
| Contract content; agree with affected owners before concurrent implementation depends on it | DOM#interface-contracts | Relocated | references/interface-contracts.md | None |
| Design issue found during implementation → explicit contract revision, revisit affected work | DOM#interface-contracts | Adapted, meaning shifted: 0.7.0 said "Do not change the contract within the test-first loop" and dropped "revisit affected work" | references/interface-contracts.md | Corrected: "Where implementation reveals a design issue, return it to the contract owner to revise the contract explicitly. Revisit affected work once the revision is recorded." |
| Seam vocabulary | DOM#module-design-vocabulary (via design-domains) | Relocated | references/interface-contracts.md#seam-vocabulary | None |
| Anti-patterns incl. tautological tests (independent expected values) and horizontal slicing | SKILL.md#anti-patterns | Preserved (verbatim) | SKILL.md | None |
| Red before green; unstated observable rule → hand off red test, leave production code unchanged until agreed | SKILL.md#rules-of-the-loop | Preserved (verbatim) | SKILL.md | None |
| One slice at a time; refactor when green; implement owns tracked delivery | SKILL.md#rules-of-the-loop | Preserved | SKILL.md | None |
| Developer testing loop for infeasible baselines and wider refactoring | VER#developer-testing-loop | Relocated (identical) | references/developer-testing.md | None |
| Standard fallback for unavailable design-domains | (none) | Introduced (standard fallback) | SKILL.md#seams | Kept |

#### Owner's question: "route contract changes to their owner"

- **Classification: Adapted, not Introduced.** In 0.6.0, `implement` step 3 already said "Route public interface decisions to the domain design owner", and `tdd` already said "Resolve a genuine interface decision with the responsible owner before changing the contract". 0.6.0 GL "Shared interface changes" was role-neutral ("Record the contract change ..."). The 0.7.0 author-side GL row ("Route the contract change to its owner. Once the contract and its compatibility or migration plan are recorded, update the branch ...") applies the existing step 3 rule to that event. The meaning is unchanged.
- One part had shifted. In `tdd/references/interface-contracts.md`, "Do not change the contract within the test-first loop" was a new absolute prohibition. It also dropped "revisit affected work". This has been corrected back to the 0.6.0 meaning (see the tdd table).
- **Stop and escalate: confirmed.** `implement` step 3 and the `tdd` "Red before green" rule are verbatim 0.6.0. Both keep the failing check, leave the affected behaviour or production code unchanged, return the decision to its owner, and resume only when the decision is recorded. `references/task-inputs.md#defect-work` keeps "unresolved decision → return to owner". At workstream level, "leave dependent work blocked" had been lost and is now restored in `coordination.md`.

#### Files changed

- `plugins/engineering-delivery/skills/manage-workstream/references/git-lifecycle.md` (step 4 recovery). An identically named, different file exists in `engineering-core/skills/setup-engineering/references/` and `engineering-delivery/skills/implement/references/`. The copies already differed before this audit.
- `plugins/engineering-delivery/skills/manage-workstream/references/coordination.md` (combined verification; leave dependent work blocked). Unique name.
- `plugins/engineering-delivery/skills/implement/references/git-lifecycle.md` (link to historical records). Same name collision as above.
- `plugins/engineering-delivery/skills/implement/references/current-documentation.md` (proposal move, glossary qualifier, Historical records section). Unique name.
- `plugins/engineering-delivery/skills/tdd/references/interface-contracts.md` (design issue wording). Unique name.

No `assets/` changes were needed. `python3 -B -m unittest discover -s tests/engineering`: 14 tests ran, OK (5 skipped).

### engineering-assurance — 0.7.0 semantic regression audit

Candidate: `plugins/engineering-assurance/skills/{code-review,verify,integrate}` at `e012eb4` (plus the edits below).
Baseline: ``v0.6.0`:plugins/engineering/skills/{code-review,verify,integrate}` and the files they linked to.
Tests: `python3 -B -m unittest discover -s tests/engineering` passes after edits (14 tests, 5 skipped).

#### integrate

0.6.0 applicable material: `SKILL.md`; `references/git-lifecycle.md` (#submit-accept-and-close, #parent-integration, #when-work-changes); `references/verification.md#evidence-validity`; `templates/delivery/change-request.md`, `review-and-verification.md`, `handoff-and-integration.md#integration-outcome`.

| Instruction | 0.6.0 source | Classification | 0.7.0 location | Action taken |
| --- | --- | --- | --- | --- |
| Read tracker, Git workflow and verification guidance first | SKILL.md | Preserved | SKILL.md | None |
| Recover already-merged request with open work item; complete only the outstanding tracker update | SKILL.md; git-lifecycle.md#submit-accept-and-close step 4 | Relocated | git-acceptance.md#recover-an-interrupted-acceptance | None. Squash/rebase landed-revision rule and "check current tracker state" kept |
| Start from change request, work item, receiving branch, criteria; confirm receiving-owner authority | SKILL.md step 1 | Preserved | SKILL.md step 1 | None |
| Review and verification records must apply to head and receiving state under evidence validity | SKILL.md step 1; verification.md#evidence-validity para 2 | Relocated | acceptance-inputs.md#evidence-validity | None. "Treat the criterion as unverified" = 0.6.0 "leave unverified" |
| What to record for evidence (commit, receiving/candidate revision, contract versions, environment, command, result, pass/fail/unverified, repro, configured record or durable Markdown) | verification.md#evidence-validity para 1 | Removed | acceptance-inputs.md#evidence-validity | Restored as first paragraph, scoped to evidence integrate records itself (for example combined parent verification) |
| Obtain missing assessment via code-review or verify | SKILL.md step 1 | Adapted | SKILL.md step 1 | None. Fallback returns the assessment request; acceptance still conditional on evidence in step 2, so no premature acceptance |
| Change request fields and essentials | templates/delivery/change-request.md | Relocated | acceptance-inputs.md#change-request | None |
| Review record structure (subject, separate per-pass dispositions, findings, limits) | templates/delivery/review-and-verification.md#review-findings | Adapted (prose summary) | acceptance-inputs.md#review-findings | None |
| Verification record structure (per-criterion verdict, repro, stale evidence, later deployment observation owner/timing/decision) | review-and-verification.md#verification-evidence | Adapted (prose summary) | acceptance-inputs.md#verification-evidence | None |
| Return blockers with criterion and revision; merge only when scope, findings, evidence and checks support it; applies to standalone, child, parent | SKILL.md step 2 | Preserved | SKILL.md step 2 | None |
| Confirm declared receiving branch; obtain verification incl. candidate merge state; record acceptance decision (durable Markdown fallback); merge by allowed strategy/retention; confirm merge and DoD before disposition; explicit closure; link merge and decision; child closure = acceptance into parent | git-lifecycle.md#submit-accept-and-close steps 2–4; #establish-execution (confirm receiving branch) | Relocated | git-acceptance.md#accept-merge-and-close | None |
| Author obligations when integrate submits the parent change request: hand off at submission, resume on remediation, refresh description/scope/evidence when candidate changes | git-lifecycle.md#submit-accept-and-close step 1 | Removed | git-acceptance.md#parent-integration | Restored as two sentences after the parent submission rule |
| Parent integration: progressive, dependency order, children target parent branch, reconcile and verify combined state, parent branch is base, submit parent CR upward and repeat review/verification/acceptance | git-lifecycle.md#parent-integration para 1; SKILL.md parent steps | Preserved / Relocated | SKILL.md; git-acceptance.md#parent-integration | None |
| Integration implementation Task for composition, post-merge conflict remediation, shared doc reconciliation; routine conflicts on child branch; parent acceptance needs no extra issue | git-lifecycle.md#parent-integration para 2 | Relocated | git-acceptance.md#parent-integration | None |
| When work changes: Receiving branch advances (reassess diff and candidate merge state, update child only under policy, refresh evidence) | git-lifecycle.md#when-work-changes | Preserved | git-acceptance.md#when-work-changes | None |
| When work changes: Shared interface changes — 0.6.0 "Record the contract change and plan. Notify affected work through the tracker. Resolve blockers, update affected branches and rerun contract and integration checks." | git-lifecycle.md#when-work-changes | Adapted, meaning shifted (narrowed to "confirm that ... are recorded and affected work is notified"; lost tracker channel, resolve blockers, update affected branches) | git-acceptance.md#when-work-changes | Corrected to 0.6.0 wording |
| When work changes: Requirements change — 0.6.0 "Update the proposal or issue and trace ... Rescope the work and reassess prior evidence before merging." | git-lifecycle.md#when-work-changes | Adapted, meaning shifted (narrowed to "confirm that the proposal or issue traces"; lost update and rescope) | git-acceptance.md#when-work-changes | Corrected to 0.6.0 wording ("documents" kept for "docs") |
| When work changes: Parent integration fails (record failing revision, expected outcome, repro; unmerged defects to author; remediation Task on parent or reviewable revert; repeat checks after correction lands) | git-lifecycle.md#when-work-changes; SKILL.md parent step 2 | Preserved | git-acceptance.md#when-work-changes; SKILL.md | None |
| When work changes: Child reverted or invalidated (reopen/replace with links; reassess dependants and parent acceptance) | git-lifecycle.md#when-work-changes | Preserved | git-acceptance.md#when-work-changes | None |
| When work changes: Examined revision or criteria change → apply evidence validity | git-lifecycle.md#when-work-changes | Adapted (link target now in skill) | git-acceptance.md → acceptance-inputs.md#evidence-validity | None |
| Record integration outcome at consolidation points and before handoff; merge-then-failed-tracker-write resumable from merge ref, disposition, pending update | SKILL.md step 3; handoff-and-integration.md#integration-outcome | Relocated | SKILL.md; assets/handoff-and-integration.md | None (asset not edited) |

#### code-review

0.6.0 applicable material: `SKILL.md`; `REVIEW-TECHNIQUES.md`; `templates/delivery/change-request.md`, `templates/work/work-item.md`, `review-and-verification.md#review-findings`; `design-domains/SECURITY.md`; `tdd/TEST-DESIGN.md#assess-a-test`; `references/verification.md#evidence-validity`.

| Instruction | 0.6.0 source | Classification | 0.7.0 location | Action taken |
| --- | --- | --- | --- | --- |
| Pin head and receiving revision; commit list; complete diff; three comparison modes; working copy snapshot; empty / partial diff handling | SKILL.md step 1 | Preserved | SKILL.md step 1 | None |
| Integration verification via verify | SKILL.md step 1 | Adapted | SKILL.md step 1 | Added standard fallback "If that skill is unavailable, return the handoff for a separate session." |
| Change request fields | change-request.md | Relocated | references/review-inputs.md#change-request | None. "Record missing essentials as a limit" judged Adapted (matches the Limits field of the review template) |
| Intent sources from work item (outcome, scope, requirements, criteria, verification, defect) | SKILL.md step 2; work-item.md | Relocated | references/review-inputs.md#work-item | None |
| Two separate passes: standards and design (incl. test quality), then intent; continue standards pass if intent missing; separate contexts for substantial reviews | SKILL.md step 2 | Preserved | SKILL.md step 2 | None. Separate standards and intent review invariant holds |
| Review techniques, design heuristics table, intent walk | REVIEW-TECHNIQUES.md | Relocated (byte-identical apart from link) | references/REVIEW-TECHNIQUES.md | None |
| Test quality checks for material tests | tdd/TEST-DESIGN.md#assess-a-test | Relocated (identical bullets) | references/test-quality.md | None |
| Conditional security guidance for trust boundary, permission, sensitive data, security control | design-domains/SECURITY.md | Adapted (design-author verbs turned into review checks) | references/security-review.md | None |
| Separate disposition per pass, cited evidence and correction, focused checks with scope, leave change unmodified, route to author | SKILL.md step 3; review-and-verification.md#review-findings | Preserved / Relocated | SKILL.md step 3; assets/review-and-verification.md | None |
| Criterion-level evidence via verify | SKILL.md step 3 | Adapted | SKILL.md step 3 | Added inputs (work item, criteria, examined revisions) and standard fallback sentence |
| Revision validity: record revisions, contract versions, environment, command/check, result; on change, determine invalidation, record why retained evidence still applies, else stale and repeat | verification.md#evidence-validity | Adapted, meaning slightly shifted ("can state why" instead of record; environment and command/check link dropped) | references/revision-validity.md | Corrected to "record why"; restored environment, command or check link and observed result for focused checks |

#### verify

0.6.0 applicable material: `SKILL.md`; `references/verification.md` (whole); `templates/work/work-item.md`; `design-domains/SECURITY.md`, `OPERATIONS.md`; `review-and-verification.md#verification-evidence`; `git-lifecycle.md#evidence-only-work`.

| Instruction | 0.6.0 source | Classification | 0.7.0 location | Action taken |
| --- | --- | --- | --- | --- |
| Read work item, requirements, DoD; repo verification guidance; Git workflow for change requests; parent/contract criteria; pin revision, receiving revision, candidate merge state; list assessable criteria | SKILL.md step 1 | Preserved | SKILL.md step 1 | None |
| Work item inputs by level, Task examined state / receiving branch, defect additions | work-item.md | Relocated | references/work-item-criteria.md | None. "Missing input blocking a verdict is a limitation; criterion unverified" judged Adapted (matches template rules) |
| Separation of developer testing, review, verification, acceptance; fresh verifier starting inputs; findings separate from fixes | verification.md#what-is-being-assessed | Adapted (table condensed to the verification row plus separation sentence) | references/verification-scope.md#what-verification-assesses | None |
| Scope table Task/Story/Feature/Epic; choose checks from outcome and risks; public interface | verification.md#verification-scope | Preserved | references/verification-scope.md#choose-scope | None |
| Evidence validity: revision-specific record, per-criterion pass/fail/unverified, repro, configured or Markdown record; invalidation, record reason for retained evidence, refresh before acceptance, rerun or unverified | verification.md#evidence-validity | Relocated | references/verification-scope.md#evidence-validity | None |
| Cover each criterion; separate observed results from assumptions; open operational decisions with owner | SKILL.md step 2 | Preserved | SKILL.md step 2 | None |
| Conditional security evidence | design-domains/SECURITY.md | Adapted ("state" → "identify" for a verifier) | references/security-evidence.md | None |
| Conditional operational evidence | design-domains/OPERATIONS.md | Adapted ("agree" → "identify the agreed"; "refer to owner" → "report as open with owner") | references/operational-evidence.md | None |
| Test-quality guidance | Not linked from verify in 0.6.0 (code-review only) | Not applicable | — | None. Verify relies on scope table and negative cases, as in 0.6.0 |
| Record verification evidence per criterion; mark missing or stale; leave work unmodified; route to author or parent integrator | SKILL.md step 3; review-and-verification.md | Preserved / Relocated | SKILL.md step 3; assets/review-and-verification.md | None |
| Evidence-only work handoff to responsible owner who accepts and closes; change request if repository changes | git-lifecycle.md#evidence-only-work | Relocated | references/verification-scope.md#evidence-only-work | None ("or review" omitted; not material for verify) |

#### Unsure judgements

- integrate fallback wording ("return the assessment request with the change request and revisions for a separate session") differs from the standard sentence but states the inputs and blocks acceptance. Left as is.
- Evidence-only acceptance by the "responsible owner" (verification.md acceptance row) was never linked from integrate in 0.6.0, so no evidence-only acceptance path was added to integrate.

### engineering-improvement: 0.7.0 semantic regression audit

Candidate: `plugins/engineering-improvement/skills/` at `e012eb4` (plus the two edits below, uncommitted).
Baseline: ``v0.6.0`:plugins/engineering/skills/{handoff,writing-for-agents,retro}` and the files they linked to.

Tests after edits: `python3 -B -m unittest discover -s tests/engineering` → 14 run, OK (5 skipped).

#### handoff

0.6.0 linked material: `SKILL.md`; `templates/delivery/handoff-and-integration.md#session-or-workstream-handoff`. No methodology reference was linked.

| Instruction (short) | 0.6.0 source | Classification | 0.7.0 location | Action taken |
| --- | --- | --- | --- | --- |
| Write a handoff so a fresh agent can continue; the issue, decision or proposal is the durable source of progress; record missing material state there when authorised; portable copy in OS temp directory when useful | handoff/SKILL.md para 1 | Preserved | SKILL.md para 1 | None |
| Use the session or workstream handoff structure | handoff/SKILL.md para 2 (link to `templates/delivery/handoff-and-integration.md`) | Relocated | `assets/handoff-and-integration.md` (byte-identical to 0.6.0 template and to the copies in `manage-workstream` and `integrate`) | None |
| Give goal, next action, repository and revisions, unresolved questions or blockers; for delivery, the issue, receiving branch and change request | handoff/SKILL.md para 2 | Preserved | SKILL.md para 2 | None |
| Template fields: goal and next action with skill, owner, records, execution state (repository, branch or examined revision, receiving branch), prerequisites and blockers with owner; goal, next action and durable links are essential; portable copy when the record is not reachable | template#session-or-workstream-handoff | Relocated | `assets/handoff-and-integration.md` | None |
| Integration outcome block, including resumption after a merge followed by a failed tracker write | template#integration-outcome (same file; not the section handoff linked to) | Relocated | `assets/handoff-and-integration.md` | None |
| Name the Engineering skills relevant to the next action | handoff/SKILL.md para 2 | Adapted (meaning shifted by distribution) | SKILL.md para 2 | Corrected: now "...and the plugin that provides each". In 0.6.0 every skill was in the one `engineering` plugin, so the skill name was enough to locate it. In 0.7.0 a fresh session may have only some plugins installed, so without the plugin name the handoff no longer lets it find or install the skill. |
| Do not duplicate other artefacts; reference by path or URL | handoff/SKILL.md para 3 | Preserved | SKILL.md para 3 | None |
| Redact secrets and personal information | handoff/SKILL.md para 4 | Preserved | SKILL.md para 4 | None |
| Arguments describe the next session's focus; tailor the document | handoff/SKILL.md para 5 | Preserved | SKILL.md para 5 | None |
| `license` frontmatter | — | Introduced (packaging metadata, no behaviour) | SKILL.md frontmatter | Kept; not an instruction |

Conclusion: handoff still records everything a fresh session needs (goal, next action, owner, durable records, execution state with revisions and receiving branch, prerequisites, blockers, redaction). The only gap was locating the named skill across split plugins; fixed.

#### writing-for-agents

0.6.0 linked material: `SKILL.md`; `SKILL-MECHANICS.md`; `references/documentation-model.md#choose-the-documents-purpose`.

| Instruction (short) | 0.6.0 source | Classification | 0.7.0 location | Action taken |
| --- | --- | --- | --- | --- |
| Scope (skills, AGENTS.md/CLAUDE.md, pointer-reached docs); read SKILL-MECHANICS for skills | SKILL.md intro | Preserved (link path updated) | SKILL.md intro | None |
| Context pointers, the two loads, information hierarchy, progressive disclosure, co-location, sprawl | SKILL.md sections | Preserved | SKILL.md, same sections | None |
| Steps and completion criteria (clarity, demand, premature completion, split across a real context boundary) | SKILL.md#steps-and-completion-criteria | Preserved | same | None |
| Choose the document's purpose when a page serves conflicting reader needs (tutorial / how-to / reference / explanation; split conflicting purposes; link canonical records) | documentation-model.md#choose-the-documents-purpose, via link in SKILL.md | Adapted (rule inlined in place of the link) | SKILL.md end of "Steps and completion criteria" | None; meaning unchanged. "Link existing canonical records when a guide or example needs their facts" is covered by the retained "Link authoritative project material from the instruction that uses it". |
| When to split (by sequence; by invocation) | SKILL.md#when-to-split | Preserved (link path updated) | same | None |
| Leading words; negation | SKILL.md#leading-words | Preserved | same | None |
| Pruning: single source of truth, environment as source, relevance and sediment, no-ops | SKILL.md#pruning | Preserved | same | None |
| Invocation choice, splitting by invocation, router skills | SKILL-MECHANICS.md | Relocated | `references/SKILL-MECHANICS.md` (only change: back-link path) | None |
| `license` frontmatter | — | Introduced (metadata) | frontmatter | Kept |

#### retro

0.6.0 linked material: `SKILL.md`; `../writing-for-agents/SKILL.md` (cross-skill call); `references/verification.md` (linked from "Implementation vs Review").

| Instruction (short) | 0.6.0 source | Classification | 0.7.0 location | Action taken |
| --- | --- | --- | --- | --- |
| Purpose: suggest environment improvements | SKILL.md intro | Preserved | SKILL.md intro | None |
| Use writing-for-agents for proposed changes to agent-facing guidance | SKILL.md step 1 | Adapted | SKILL.md step 1 | Plugin added ("in Engineering Improvement (`engineering-improvement`)") to meet the 0.7.0 transition rule. Fallback "If that skill is unavailable, record the proposed change and its evidence for a separate session" is the minimum needed for independent execution; kept. It does not cause premature progression: retro only proposes, and implementation still needs approval and tracked work (step 4). |
| Evidence: read primary sources (session logs; for a workstream, work items, review findings, revision-linked checks, remediation); default scope is the current session; separate observed failures from hypotheses | SKILL.md step 2 | Preserved | SKILL.md step 2 | None |
| Candidate categories (navigation, automated checks incl. reading the repo's own check command, coding standards incl. mechanical vs judgement and smallest evidenced change, AGENTS.md, tool economy, no-ops, information access) with "use when" conditions | SKILL.md step 3 | Preserved | SKILL.md step 3 | None |
| Check existing guidance first; rank by impact and recurrence; per candidate give observed evidence, specific change, owner, and how to check it helped; approved implementation goes to tracked work | SKILL.md step 4 | Preserved | SKILL.md step 4 | None |
| Implementation vs review context pressure | SKILL.md#implementation-vs-review | Preserved | same | None |
| Independent review checks standards against the diff "following the verification guidance" | SKILL.md#implementation-vs-review → verification.md (table row "Independent code review", para on fresh reviewer) | Adapted (rule inlined) | SKILL.md#implementation-vs-review | None; inlined text states the review question (diff vs intended change, standards, architectural contracts), findings tied to locations, scope and revision, and findings kept separate from fixes. The rest of verification.md (testing loop, scope table, evidence validity) governs delivery and verification activities, not a retrospective's own output, so it is not material here. |
| Files: CLAUDE.md/AGENTS.md sparingly; CODING_STANDARDS.md at review; docs; skills | SKILL.md#files | Preserved | same | None |
| `license` frontmatter | — | Introduced (metadata) | frontmatter | Kept |

Evidence requirements: intact. Step 2 (primary sources, revision-linked checks, observed vs hypothesised) and step 4 (observed evidence, owner, check that it helped, approval before tracked work) are word-for-word identical to 0.6.0.

#### Priority invariants touched by this plugin

- Provider and harness independence: no slash commands or out-of-skill links remain in the three skills (links are `assets/...`, `references/...`, `../SKILL.md` inside the skill).
- Recovery from interrupted Git and tracker operations: the resumption sentence in the handoff asset is unchanged.
- Separate standards and intent review: retro's inlined review rule keeps review independent of authoring.
- Revision-specific evidence: handoff keeps revisions and receiving branch; retro keeps revision-linked checks.

#### Files changed

- `plugins/engineering-improvement/skills/handoff/SKILL.md` (one sentence)
- `plugins/engineering-improvement/skills/retro/SKILL.md` (one sentence)

No `assets/` or `references/` files changed.
