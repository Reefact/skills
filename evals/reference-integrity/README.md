# Evals for reference-integrity

Scenarios for the skill in [`reference-integrity`](../../reference-integrity/SKILL.md). The
scenarios and their assertions are in [`evals.json`](evals.json); [`scenarios.md`](scenarios.md)
summarises them. E01 to E13 must trigger the skill. N01 to N03 are negative controls: a pass means
the skill was not loaded and the answer did not turn into a reference audit. E01 to E11 use fictional
fixtures supplied inline in the prompt; E12 and E13 point to live articles and need web access.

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
session; default settings; web access only in E12 and E13). Date: 2026-12-03.

Everything is kept in [`results/2026-12-03/`](results/2026-12-03/):

- `runs/<scenario>-<with|without>-<label>/`: labels r1–r3 for round 1, v1–v3 and w1–w3 for round 2. Each holds `prompt.txt`, `response.md`
  and, where the baseline was reused, `REUSED`.
- `skill-access-trace.txt`: the activation trace.
- `grades/<label>/`: blinded grades, mapping and unblinded summary.
- `cold-read.md`: the README cold read.

## Results

### Round 1: first release (runs r1 to r3)

These results are for the first committed version. E04 then required plain `[1]` calls; its assertion
was changed in round 2.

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

**Changes to the skill.** None in round 1. No failure or uncertain check traced back to a sentence of
the skill. The README was written after the runs, and its cold read is in
`results/2026-12-03/cold-read.md`. All four findings were applied.

### Round 2: superscript calls and live articles (runs v1 to v3, then w1 to w3)

**What changed.**
- The style owner asked for calls in superscript (`<sup>[3]</sup>`). The rule went into
  `references/citation-style.md`. The source article itself shows its calls inline before the
  final punctuation, so that placement was kept.
- E04 now also requires superscript, and E10 has a fifth assertion for it.
- New scenarios:
  - E11: plain-text output, where superscript is impossible.
  - E12 and E13: live reefact.net articles, run with web access. Their `note` in `evals.json`
    records what the eval author checked on the page on 2026-12-03. Graders received that note
    as ground truth; the agents never did.
- Baselines for scenarios whose prompt and assertions did not change were reused from round 1 (see
  the `REUSED` files) and regraded against the new assertions. E03's w2 and w3 baselines both reuse
  the single r1 run.

**Before the fixes (v1 to v3).** With the skill:

| Scenario | Result | What failed |
| - | - | - |
| E01–E03, E05–E09 | pass, 1 run each | – |
| E04 | 2 of 3 | v2 found that a superscript alone would break *vient de [A]*, so it kept inline calls. |
| E10, E11 | 3 of 3 | – |
| E12 | 2 of 3 | v3 opened with "It's fine to share" and closed with "I can't sign off". It also did not say how much of the article it had read. |
| E13 | 1 of 3 | v1 and v2 grouped the external call links into one finding but gave only examples ("such as [3]"), not the list of calls. |

**Fixes, one sentence each, answering those failures.**

- `citation-style.md`: when a call is a word of the sentence, name the source from its entry and
  attach the call to that name, and report the change.
- `SKILL.md` step 5: a grouped finding "lists every affected occurrence".
- `SKILL.md` step 5: the scope says what was read of the document itself and when.
- `SKILL.md` step 5: every verdict, including an opening one, stays consistent with open checks:
  no "fine", "ready" or "safe to share" while checks remain open.

**After the fixes (w1 to w3), with the skill.** E01, E02 and E04–E13 passed in w1. E04, E12 and E13
passed in w2 and w3 (3 of 3 each). E03 failed in w1: it opened with "the attribution to the book is
confirmed", meaning the publisher listing, which the grader read as an overclaim. E03 passed in w2
and w3, so 2 of 3; it had also passed in r1 and v1. No sentence of the skill explains this one-off,
so nothing was changed for it.

**Baselines in round 2 (distinct runs only).**

| Scenario | Without the skill | Why it failed |
| - | - | - |
| E04 | 0 of 3 | Author-date. |
| E10 | 0 of 3 | Plain inline calls. |
| E11 | 0 of 3 | Switched to author-date. |
| E12 | 0 of 3 | No access date, the missing bibliography not reported, and all three cleared the article for sharing. |
| E13 | 0 of 3 | No default style: it missed the external call links and the superscript rule. |

**Triggering.** The skill was opened in every *with* run, and never opened in a *without* run (see
`skill-access-trace.txt`). In E12 and E13 the *with* runs used the web for the article and for the
book's publisher pages, and no metadata was invented. The negative controls were not rerun in
round 2, because the description did not change.

**Side effect seen in the grades.** In verification-only tasks (E01, E02, E03), graders several
times noted that the response with the skill added default-style formatting advice nobody had
asked for, such as superscript or a missing DOI link. This never failed an assertion, but it adds
length.

## Limitations

- Without the skill, the model already passed every check in E01–E03 and E05–E08. Measured
  gains come from three places: the default style (E04, E10, E11, E13), keeping "unverified"
  separate from "contradicted" (E09), and the live-article audit (E12: access stated, no
  premature clearance). Structure (scope, coverage, explicit verdicts) was not scored.
- Ten scenarios ran once per condition. Only the four with a failure or an uncertain check were
  rerun (three runs each).
- E01–E11 use short fictional fixtures with inline evidence. E12 and E13 use two live articles by
  the skill's owner, which can change after 2026-12-03. Only one cited book was reached, and only
  through publisher previews. No paywalled full text, long document or multi-article corpus was
  tested, and no files were edited.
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
