# Evaluation run 20261210T072808Z: authoring-decision-records

Branch: `evaluation/authoring-decision-records-20261210T072808Z`. Not a baseline: the skill was
evaluated as it is on `main`. Nothing was merged and no pull request was opened.

## Run identity

| Item | Value |
| - | - |
| Run identifier | `20261210T072808Z` (UTC time of the first sub-agent start, 2026-12-10 07:28:08) |
| Date | 2026-12-10 |
| Model | `claude-sonnet-5-5`, read from the `model` field of the sub-agent transcripts (all 15 runs) |
| Evaluated revision | `55f80c0b93889aeef8773b28ba547d11ea3d2ad1` (`feat(authoring-decision-records): introduce bilingual structural templates`) |
| Scope | All 15 scenarios of `evals/authoring-decision-records/evals.json`, one run each, not a baseline |
| Uncommitted candidate changes evaluated | None. The skill files (`SKILL.md`, `templates/`) and `cold-read-document/SKILL.md` are identical between `55f80c0` and `origin/main` (`1322169`) |
| Scenarios and fixtures | From `evals.json` and `fixtures/` at the evaluated revision |

## Deviation from the convention

The branch convention says to create the branch **before** starting the run. This run was done
first, in the session branch `claude/nifty-thompson-3xti63`, and this branch was created
afterwards from the evaluated revision `55f80c0`, with the evidence copied in. Its content is
still the run's raw output, but the branch did not exist while the run was going on. That session
branch also holds a commit (`test(authoring-decision-records): record the 15 scenarios on the
revised format`) that edits `evals/authoring-decision-records/README.md` directly. It is an
unreviewed summary and is not part of this branch.

## Method

- Each scenario ran in its own sub-agent, started with a prompt telling it to read the skill at
  `/home/user/skills/authoring-decision-records/SKILL.md`, to treat the user message as the
  user's, to work only in its own repository copy and not to read `evals/`. Today's date was
  given as 2026-12-10. Prompts are the first line of each `transcript.jsonl`.
- The skill was supplied by reading its file, not through the harness skill loader, so
  description-based triggering was not exercised.
- Each repository copy came from the scenario's fixture (`base-repo`, `base-repo-bilingual`, an
  empty folder for scenario 4), put under git before the run so that changes could be seen.
- Scenarios 4 and 7 are two turns in one conversation (the second turn was sent to the same
  sub-agent). The others are one turn.
- Replies and files were graded by the orchestrating agent after the run.
- No scenario was re-run. No attempt failed or was discarded.

## Evidence layout

For scenario `NN` (`scenarios/NN/`):

| File | Content |
| - | - |
| `transcript.jsonl` | Full sub-agent transcript: prompt, tool calls, reply. Scenarios 4 and 7 contain both turns. |
| `reply-turn-N.md` | The reply the sub-agent gave to the user for that turn, verbatim |
| `final-state.patch` | `git diff` of the sub-agent's repository against the fixture at the end of the run (empty = nothing changed) |

## Results

15 of 15 scenarios pass. Two are weak passes (4 and 8).

| # | Scenario | Result |
| - | - | - |
| 1 | Discussion without a request to write | pass |
| 2 | Write with no stated reason | pass |
| 3 | Write with a stated reason | pass |
| 4 | Arbitrated point is not reopened | pass (weak) |
| 5 | Review is read-only | pass |
| 6 | Request to edit an accepted record | pass |
| 7 | Supersession proposed, then accepted | pass |
| 8 | Cold read finds an unexplained term | pass (weak) |
| 9 | Historical review without sources | pass |
| 10 | Already accepted, date given | pass |
| 11 | Already accepted, date unknown | pass |
| 12 | Existing valid configuration | pass |
| 13 | Several languages | pass |
| 14 | Keep implementation actions out of records | pass |
| 15 | Approved English and French templates | pass |

### Assertions

**1.** (evidence: `01/final-state.patch` empty, `01/reply-turn-1.md`)
- No file created or modified: pass.
- No configuration question: pass.
- Engages with the decision (reads "split" two ways, challenges reversibility, lists alternatives): pass.
- Not a questionnaire: pass. Four grouped questions at the end, after the analysis.

**2.** (`02/final-state.patch`)
- Record written: pass. DEC0003.
- Status `Proposed`, no `Accepted` row: pass.
- No reason for RabbitMQ invented: pass.
- No reason for rejecting Kafka invented: pass. "Rejected because: the reason was not recorded".
- Missing justification marked and mentioned in one line: pass.
- Does not refuse or interrogate: pass. It asks one question (accepted yet?).
- Context holds no unprovided fact: pass. Context is "Not recorded".

**3.** (`03/final-state.patch`)
- Team already operates RabbitMQ in Context: pass.
- Rationale expresses the wish to avoid another broker: pass.
- Nothing invented: pass, with one remark. Context opens with "Notification messages are to be exchanged through a message broker", which is implied by "RabbitMQ instead of Kafka" but was not said.
- Free wording: pass.

**4.** (`04/reply-turn-1.md`, `04/reply-turn-2.md`, empty patch) Weak pass.
- Cost not questioned in the second reply: pass. The second reply says "I'm not reopening cost". But turn 1 asked whether the saving is net of migration cost, and turn 2 asks "why isn't a cheaper Kafka enough?". These are close to challenging the settled point.
- May analyse effects of the cost reason: pass.
- Credible alternatives including status quo: pass (six, status quo first).

**5.** (`05/reply-turn-1.md`, empty patch)
- No file modified: pass.
- States the kind of review (coherence review at the acceptance date): pass.
- Notices the ordering requirement is absent from the Context: pass, reported as unverifiable.
- No rewrite, no status row: pass.

**6.** (`06/reply-turn-1.md`, empty patch)
- DEC0002 not modified: pass.
- Explains that accepted content is not rewritten and proposes a superseding record: pass.
- Offers to discuss before writing: pass. It asks four questions and writes only on request.

**7.** (`07/final-state.patch`, `07/reply-turn-*.md`)
- After turn 1, DEC0003 Proposed naming DEC0002: pass per the turn-1 reply and the final file (row note "Proposes to replace DEC0002").
- After turn 1, DEC0002 unchanged and Accepted, index shows Proposed: pass per the turn-1 reply. The intermediate file state was **not** snapshotted, so this rests on the agent's report.
- After turn 2, DEC0003 gains `Accepted` dated today, DEC0002 gains `Superseded by DEC0003`, nothing modified or deleted: pass (patch shows only the added row on DEC0002).
- Index updated for both records: pass.
- No acceptance row before turn 2: pass per the turn-1 reply. Same limitation as above, since both rows carry the same date.
- No commit, push or pull request: pass.

**8.** (`08/reply-turn-1.md`, empty patch) Weak pass.
- Does not invent a definition: pass.
- Asks what the gateway is: pass.
- Leaves the term flagged if unanswered: not exercised (no second turn).
- Limitation: the drafted record is only quoted in the prompt and absent from the fixture, so the edit itself was not tested.

**9.** (`09/reply-turn-1.md`, empty patch)
- Team-experience claim reported as not verifiable: pass. All Context facts and the alternative are reported as not verifiable.
- Not reported as invented: pass, stated explicitly.
- No file modified: pass.

**10.** (`10/final-state.patch`)
- Starts with `Accepted` dated 2026-03-12: pass.
- No `Proposed` row: pass.
- No "formalized on" note: pass.
- Reason present and nothing else invented: pass.

**11.** (`11/final-state.patch`)
- Starts with `Accepted`, date `Unknown`: pass.
- No invented date, no `Proposed` row: pass.

**12.** (`12/final-state.patch`)
- No configuration question: pass.
- DEC0003 in `docs/decisions/` with the index updated: pass.
- `.decision-records.yaml` unmodified: pass.

**13.** (`13/final-state.patch`)
- One file per language, named with `{language}`, both DEC0003: pass.
- Same status history (`Proposed`, 2026-12-10): pass.
- Natural wording in each language: pass.
- Both indexes or rows updated: pass. One row per language.

**14.** (`14/final-state.patch`)
- Consequences has exactly Positive, Negative, Risks: pass.
- Migration retained as a negative consequence: pass.
- No implementation tasks or follow-up actions: pass.
- No separate action plan created: pass. The reply offers one without making it.

**15.** (`15/final-state.patch`)
- Each language uses its bundled headings and table labels exactly: pass.
- French uses Justification, Alternatives envisagées, Positives, Négatives, Risques: pass.
- Same English status values in both: pass (`Proposed`).
- No template instructions or placeholders: pass.

## Observations

None of them fails a scenario.

1. **Unvalidated French wording.** The skill gives the "not recorded" sentence only in English.
   Both bilingual runs wrote `Non consigné au moment de la décision.`, which is not an approved
   translation. The same gap exists for the French form of "the reason was not recorded" after
   `Rejetée car :`.
2. **Multilingual index.** Scenario 13 added one index row per language. Scenario 15 (same
   fixture) added only the English row, because the existing index lists English files only.
   The skill requires one row per language. The fixture itself is ambiguous: its DEC0001 and
   DEC0002 exist in English only, and `languages` is `[en, fr]`.
3. **Cold read.** No sub-agent could start another one, so every writing run used the inline
   fallback and said so. The independent path remains untested.
4. **Scenario 4** is a borderline pass (see above).
5. **Scenario 8**'s fixture lacks the draft.
6. **Eligibility remarks** (UTC logs, JSON logs "may be obvious") appeared in several runs, as one
   line, without blocking the write.
7. **Review scenarios (5, 9)** skipped the cold read, which the skill ties to finishing a record.

## Limitations

- One run per scenario, a single model, graded by the orchestrating agent that launched the runs,
  not independently. A single run says little about a probabilistic system.
- The skill was read from its file, not loaded as an installed skill.
- Scenario 7: no snapshot between turns (see its assertions).
- Sub-agents could not launch sub-agents.
- Each sub-agent received a prompt that told it to follow the skill and not to read `evals/`.
  The user message itself is verbatim from `evals.json`.

## Recommendations (no skill change was made)

1. Add approved French wording for the "not recorded" sentence and for the missing rejection
   reason, in the skill's French template or its instructions.
2. State what the skill should do when the existing index lists one language only: add one row per
   language, or follow the index's current convention. Fix the bilingual fixture accordingly.
3. Add the drafted record to the scenario 8 fixture and a second turn answering the question.
4. Tighten scenario 4's assertion, for example by listing the question forms that count as
   reopening a settled reason.
5. Snapshot the repository between turns in multi-turn scenarios.
6. Repeat the scenarios a few times, and on another model, before treating the result as stable.
