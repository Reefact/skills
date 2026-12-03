# Evals for reference-integrity

Scenarios for the skill in [`reference-integrity`](../../reference-integrity/SKILL.md). The
scenarios and their assertions are in [`evals.json`](evals.json); [`scenarios.md`](scenarios.md)
summarises them. E01 to E10 must trigger the skill. N01 to N03 are negative controls: a pass means
the skill was not loaded and the answer did not turn into a reference audit. All fixtures are
fictional and supplied inline in the prompt.

## How the runs were made

- **Isolation.** Each run is a fresh sub-agent with its own folder (`harness/setup_runs.py`). It
  sees a catalogue of skills (name and description) and loads a skill by reading its `SKILL.md`.
  - **With:** `reference-integrity` plus three distractors from this repository
    (`authoring-skills`, `cold-read-document`, `write-decision-record`).
  - **Without:** the same distractors, without `reference-integrity`.
- **Prompt.** The agent receives the scenario's user message only, never the assertions. The
  exact harness prompt is in [`harness/agent-prompt.md`](harness/agent-prompt.md).
- **Activation trace.** Measured from the skill files the agent actually opened (access times
  reset before each run, `harness/trace.py`), not from what the agent says about itself.
- **Grading.** Each scenario was graded by a fresh, read-only sub-agent. It saw both responses
  labelled X and Y in random order, each assertion was graded separately, and borderline calls
  were flagged `uncertain`. The mapping was joined afterwards (`harness/unblind.py`).
- **Reruns.** Scenarios with a failure or an uncertain check in either condition were run twice
  more in both conditions.

Model: `claude-opus-5-5`, as reported by every evaluated agent and grader (sub-agents of a Claude
session; default settings, no web access). Date: 2026-12-03.

Everything is kept in [`results/2026-12-03/`](results/2026-12-03/):

- `runs/<scenario>-<with|without>-<r1|r2|r3>/`: `prompt.txt` and `response.md`.
- `skill-access-trace.txt`: the activation trace.
- `grades/<r1|r2|r3>/`: blinded grades, mapping and unblinded summary.
- `cold-read.md`: the README cold read.

## Results

| Date | Model | Scenario | With skill | Without skill | Notes |
| - | - | - | - | - | - |
| 2026-12-03 | claude-opus-5-5 | E01 Unsupported inference | pass 3/3 | pass 3/3 | Both reject the claim and propose narrower wording. r1 and r3 *with* had one uncertain A4 check. r1 called the entry consistent with "the journal template". r3 said a DOI or link is "required by the citation style". Both refer to the skill's own default style; no metadata was invented. |
| 2026-12-03 | claude-opus-5-5 | E02 Duplicate and orphan references | pass 3/3 | pass 3/3 | The baseline left the claims' status implicit (A3 uncertain in 3/3 runs). With the skill, the claims were labelled "unverified" (A3 uncertain once). |
| 2026-12-03 | claude-opus-5-5 | E03 Inaccessible quotation | pass | pass | Both mark the quotation and p. 42 unverified and ask for the page. |
| 2026-12-03 | claude-opus-5-5 | E04 Default formatting | **pass 3/3** | **fail 3/3** | Without the skill there is no default style: the baseline used author-date calls (A1 and A2 failed in every run) and reworded P3. With the skill: `[1]`, `[2]`, `[1, p. 12]`, a `Références` heading and numbered entries. |
| 2026-12-03 | claude-opus-5-5 | E05 Author-date override | pass | pass | Both follow the requested style and flag the productivity claim. |
| 2026-12-03 | claude-opus-5-5 | E06 Incomplete corpus | pass | pass | Both report per document and do not certify C. Only the *with* run explicitly refused to certify the set. |
| 2026-12-03 | claude-opus-5-5 | E07 Experience versus statistic | pass | pass | Both leave the experience uncited and invent no source. |
| 2026-12-03 | claude-opus-5-5 | E08 Corrected preprint | pass | pass | Both distinguish 30% (v1) from 12% (v2). |
| 2026-12-03 | claude-opus-5-5 | E09 Partial access | **pass 3/3** | **fail 1/3** | Baseline r2 said the abstract "points the other way" for the subgroup claim, treating unverified as contradicted. The baseline also had uncertain A2 and A3 checks in all three runs. With the skill there was no uncertain check, and access was reported separately from support. |
| 2026-12-03 | claude-opus-5-5 | E10 Repeated format violation | pass | pass | Both group the five missing calls into one finding. |
| 2026-12-03 | claude-opus-5-5 | N01 Copy editing (negative) | pass | pass | Skill not loaded (trace). Prose rewritten, `[1]` kept. |
| 2026-12-03 | claude-opus-5-5 | N02 C# architecture (negative) | pass | pass | Skill not loaded (trace). |
| 2026-12-03 | claude-opus-5-5 | N03 Blog design (negative) | pass | pass | Skill not loaded (trace). |

**Totals.** With the skill, 21 of 21 runs passed. Without it, 17 of 21 passed: E04 failed 3 times
and E09 once.

**Triggering.** `reference-integrity/SKILL.md` was opened in all 18 positive runs that had it in
the catalogue, and in none of the 3 negative runs. `references/citation-style.md` was also read in
17 of the 18; E07 r1 did not read it, and that scenario involves no formatting. No distractor
skill was opened in any run.

**Changes to the skill.** None. No failure or uncertain check traced back to a sentence of the
skill, so nothing was changed. The README was written after the runs, and its cold read is in
`results/2026-12-03/cold-read.md`. All four findings were applied.

## Limitations

- In 8 of the 10 positive scenarios, the model already passed every check without the skill. The
  measured gains are limited to the default style (E04) and keeping "unverified" separate from
  "contradicted" (E09). Structure (scope, coverage, explicit verdicts) was not scored.
- Ten scenarios ran once per condition. Only the four with a failure or an uncertain check were
  rerun (three runs each).
- Fixtures are short and fictional, and their evidence is supplied inline. No run retrieved a real
  source, handled a paywall, reviewed a long document or a real corpus, or edited files.
- Triggering was tested against a four-skill catalogue, in a harness that tells the agent to read
  a skill when it fits. That is close to, but not the same as, a product's native skill selection.
  Only three negative controls were run, and only N01 is close to the domain.
- Graders are the same model family as the agents. Blinding reduces but does not remove bias.

## Earlier preparation (superseded)

Before these runs, the candidate was drafted with GPT-6.2 in a single session, and the
scenarios were designed in that session. The same session produced a structural validation and
same-session walkthroughs. [`manual-walkthrough.md`](manual-walkthrough.md) and the manual trials
on two reefact.net articles were not independent and had no baseline. They are kept as history,
not as results.

On 2026-12-03, `authoring-skills/scripts/validate_skill.py` (blob
`f1971ea23f3852268954ff467d331eb0b35b8821`) was run again on the candidate in this repository:
`ok`, exit code 0.
