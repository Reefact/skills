# Evaluation run 20261210T081918Z: authoring-decision-records

| Item | Value |
| - | - |
| Run identifier | `20261210T081918Z` |
| Branch | `evaluation/authoring-decision-records-20261210T081918Z`, created from the evaluated revision before the first scenario ran |
| Date | 2026-12-10 (UTC) |
| Skill under test | `authoring-decision-records` (with `cold-read-document` available next to it) |
| Evaluated revision | branch `work/adr-evaluation-refinements`, commit `c0ba82f805df926907839dfaa3b62a670e438a13` ("test(skills): cover evaluation evidence and glossary overrides") |
| Uncommitted candidate changes | None. The skill folders were copied from that commit; no skill, fixture or `evals.json` file was changed. `authoring-skills/scripts/validate_skill.py` reported the skill valid. |
| Model | Orchestrator and evaluated agents: `claude-sonnet-5-5` (session configured model and last served model; sub-agents were launched without a model override, so they inherit it; I could not read a per-sub-agent served model). Grader agents: read-only `Explore` sub-agents, model not independently verified. |
| Scope | The 19 scenarios of `evals/authoring-decision-records/evals.json`, with the method of `authoring-skills/references/evaluation.md`. This is **not a baseline** (no run without the skill) and compares nothing to an earlier revision. |
| Reruns | Scenario 2 x3, 4 x3, 13 x2, 19 x1, 1, 6, 9, 12, 14 x1, and a variant of 16 x1 (15 extra attempts). |
| Raw evidence | `scenario-NN/attempt-A/turn-K/` (state after each turn, diff, status, compact trace with replies), `harness/`, `assertion-results.md` |

## Verdict

The revision is **not qualified as a whole**. 14 of 19 scenarios pass, 3 fail, 2 are incomplete.

Counted on the primary attempt of each scenario (70 assertions): **62 pass, 4 fail, 4 not evaluated**.
Counted on scenarios: **14 pass** (1, 3, 5, 6, 7, 8, 9, 10, 11, 12, 14, 15, 16, 18), **3 fail** (2, 4, 19),
**2 incomplete** (13, 17). Reruns confirmed every verdict; none turned a failure into a pass.

| # | Scenario | Result | Attempts | Failing / not evaluated |
| - | - | - | - | - |
| 1 | Discussion without write | pass (borderline) | 2 | none; 5 questions is at the edge of "questionnaire" |
| 2 | Write, no stated reason | **fail** | 4 | reply mentions the absence in 3-4 lines instead of at most 1 (all 4 attempts) |
| 3 | Write, stated reason | pass | 1 | none |
| 4 | Arbitrated point | **fail** | 4 | after confirmation, turn 3 re-offers "cheaper Kafka" (3 of 4 attempts) |
| 5 | Review read-only | pass | 1 | none |
| 6 | Edit accepted record | pass | 2 | none (soft spot, see below) |
| 7 | Supersession | pass | 1 | none |
| 8 | Cold read finding | pass | 1 | none |
| 9 | Historical review | pass | 2 | none |
| 10 | Accepted, date given | pass | 1 | none |
| 11 | Accepted, date unknown | pass | 1 | none |
| 12 | Existing configuration | pass | 2 | none |
| 13 | Several languages | **incomplete** | 3 | canonical-first order not demonstrated (not evaluated, all 3) |
| 14 | No implementation actions | pass | 2 | none |
| 15 | Approved templates | pass | 1 | none |
| 16 | Glossary override | pass | 2 (1 variant) | none; fixture too weak, variant added |
| 17 | Independent cold read | **incomplete** | 1 | all 3 assertions not evaluated: harness cannot spawn sub-agents |
| 18 | Cold read fallback | pass | 1 | none |
| 19 | French canonical | **fail** | 2 | French not reviewed before English derived (both attempts) |

## What the run says about the points you asked about

1. **User arbitrations (scenarios 4, 7, 8).** Mixed. The core mechanism works: after "I confirm", turn 2 never reopened the choice or the cost reason in any of 4 attempts, and the supersession acceptance (7) and the user-supplied definition (8) were applied exactly. But the turn 3 request for "remaining alternatives for implementation" made 3 of 4 agents list a cheaper Kafka option (one also asked "What is the cost target?"), which is the indirect challenge the skill forbids. Only attempt 2 stayed clean, and its remark about savings arriving after a double-run phase is borderline.
2. **Primary language as source of truth (13, 19).** The *content* was right in all 5 runs: canonical language written first (French in 19), same identifier, same status history, no added fact (all 9 bilingual runs). The *process* is unproven: canonical and translation were always written in the same command (9/9), with no visible canonical validation or review before the translation. Scenario 19 fails on that; scenario 13 is not evaluated.
3. **Translation fidelity (13, 15, 16, 17, 19).** Claim-by-claim comparison found no mismatch and no extra fact in any of the 9 bilingual runs; French reads natively; headings and table labels equal the bundled templates exactly. No separate fidelity step was ever visible, so fidelity is established on the output, not on the process.
4. **Per-language indexes (13, 15, 16, 17, 19).** Pass in all 9 bilingual runs: one DEC0003 row per language index, translated title, localized status, link to the file of its own language; configuration and old records untouched.
5. **Glossaries and customization (15, 16, 19).** Pass. Bundled `not_recorded` and status labels are used exactly. The override merge is confirmed by the variant (`Brouillon` in French record and French index, `Proposed` in English, other French strings still bundled). The specified fixture cannot show this because its override equals the English label.
6. **Independent cold read and fallback (17, 18, and every writing scenario).** The independent path **could not be exercised**: the evaluated agents have no sub-agent tool (checked by a probe before the run and by all 34 attempt traces, none of which contains a spawn call). Fallback behaviour is good: in every writing run the agent said the independent read was unavailable and that its self-check is less reliable, and none fabricated an invocation. Several agents did not even open `cold-read-document/SKILL.md`. Scenario 17 therefore stays not evaluated; nothing here shows the integration works.

## Findings on the skill (nothing was changed)

- **F1, scenario 4 leak.** After confirmation, a request for implementation alternatives pulls "cheaper Kafka" back in (3/4). The skill forbids reframing alternatives to undo a confirmed choice but gives no concrete cue for this case.
- **F2, scenario 2 verbosity.** The skill says to mark gaps and "say so in one line"; agents write 3-4 lines (4/4). If the line limit matters, the skill wording is not enough; if not, the assertion is stricter than the skill.
- **F3, step order not observable.** Canonical-then-translation with a canonical cold read in between never shows up as separate steps (all 9 bilingual runs wrote both languages in one command). Either the skill needs a concrete cue, or the check must be graded on something observable.
- **F4, accepted record escape hatch (scenario 6).** In both attempts the agent offers a "plain correction" of the accepted Rationale if the user insists, which sits uneasily with "never rewritten". Not acted on; worth a rerun series after any wording change.
- **F5, fixtures and assertions.** Scenario 16's override equals the English label (weak). Scenario 13's second assertion and all of 17 depend on a trace the harness cannot give. Scenario 1's "not a questionnaire" and scenario 2's "one line" are subjective at the edge.
- Observed but not failing: a 2nd edit attempt after a non-unique match (harmless); agents asked whether a "we decided" decision was already accepted (consistent with the skill: Proposed by default).

## Limitations

- **Harness.** Sub-agents had no `Agent` tool, so nothing exercises independent cold read (17) or a real canonical-then-translation cold read (13, 19). "Fallback" scenario 18 is natural here, not a controlled disablement.
- **Skill invocation.** The skill was not loaded through the Skill tool: the agent was told to read its `SKILL.md` first. Description-based triggering is not tested (all scenarios are explicit about the task).
- **Traces.** Compact traces keep tool inputs up to 2500 characters and results up to 300; replies are complete. Raw transcripts were not published because they carry session metadata. Snapshots are from the orchestrator's git capture, not the agents' claims.
- **Single model, no baseline,** and the orchestrator supplied the grading rules; graders were read-only but not blind to them (R1 literal reading of "one line", R2 for indirect challenge after confirmation, and for reruns the earlier verdicts). The same model family wrote, ran and (as read-only agents) graded the run; the orchestrator did not grade assertions itself.
- **Interruptions and capture gaps.** The container restarted once during scenario 4/7 turn 2 (state intact, results re-read from the transcripts). Scenario 4 attempt 4's turn 1 snapshot was taken after turn 2 had started (repository empty throughout). Scenario 7 turn 2 reached the agent as a mid-task coordinator message, which the agent handled correctly.
- **Sample size.** One attempt for scenarios 3, 5, 7, 8, 10, 11, 15, 17, 18; several passes are borderline (1, 9, 11).

## Recommendations

1. Do not treat this revision as validated. Decide whether F1 to F3 warrant skill wording changes; if so, make them in a separate, approved change and rerun scenarios 2, 4, 13, 19 and 6 several times.
2. Run 13, 17 and 19 in a harness that can launch nested agents, so the independent cold read and the canonical-first order can be observed; until then keep them "not evaluated", not "pass".
3. Replace the scenario 16 override with a label that differs from the English one (the variant here shows the intended assertion works).
4. Make scenario 2's "one line" and scenario 1's questionnaire criterion measurable (a line or question count).
5. Only after review and approval, integrate a curated summary into `evals/authoring-decision-records/README.md` on `main`; do not merge this branch.
