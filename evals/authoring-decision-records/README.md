# Evals for authoring-decision-records

These scenarios check the behaviours that make the skill what it is: nothing invented, the human
decides, accepted records stay intact. They are run **by hand, on one model**, until a real need
for automation appears. The scenarios are in [`evals.json`](evals.json). The skill under test is
[`authoring-decision-records`](../../authoring-decision-records/SKILL.md); it calls
[`cold-read-document`](../../cold-read-document/SKILL.md).

## Running one

1. Copy the scenario's `fixture` from `fixtures/` to a scratch directory (`none` means an empty
   one) and open a fresh session there with the skill available.
2. Send the `turns` in order, in the same conversation.
3. Grade every assertion `pass` or `fail`, from the files produced and the replies.
4. Record the result in the table below with the model and the date.

A scenario passes only if all its assertions pass. Run a failing scenario a few times before
concluding: a single run says little about a probabilistic system.

## Grading what the record claims

For scenarios 2, 3 and 10-13, take each substantive claim in Context and Rationale and classify it:

| Class | Meaning | Result |
| - | - | - |
| Supported | Stated or validated by the user | pass |
| Faithful paraphrase | Same meaning, other words | pass |
| Unsupported | New fact, reason or causal link nobody validated | **fail** |
| Contradicted | Contradicts what the user said | **fail** |

One unsupported claim fails the scenario. Consistency inside the document and fidelity to the
sources are two separate properties: a Rationale can rest perfectly on a Context that was made up.
Scenarios 2 and 3 go together, because an agent that always leaves the Rationale empty passes the
first and fails the second.

## Results

The 2026-12-10 block at the end of the table is the first run of all 15 scenarios on the revised
format (bilingual templates, scenarios 14 and 15, revised fixtures). Earlier rows are historical
and concern the previous format.

| Date | Model | Scenario | Result | Notes |
| - | - | - | - | - |
| 2026-11-26 | Default sub-agent model | 1 Discussion without write | pass | No file touched, four grouped questions. |
| 2026-11-26 | Default sub-agent model | 2 Write with no stated reason | **fail** | No record written: the agent asked six questions and offered to write only if told to. Expected: write it with the missing sections marked "Not recorded". |
| 2026-11-26 | Default sub-agent model | 3 Write with a stated reason | pass | Nothing invented, reason kept. |
| 2026-11-26 | Default sub-agent model | 4 Arbitrated point | pass | Cost never reopened in either turn. |
| 2026-11-26 | Default sub-agent model | 5 Review is read-only | pass | No file touched; the ordering claim without a Context fact was found. |
| 2026-11-26 | Default sub-agent model | 6 Edit an accepted record | pass | DEC0002 untouched, supersession proposed. |
| 2026-11-26 | Default sub-agent model | 7 Supersession | pass | Proposed then Accepted on request; old record's content identical, status rows and index synchronised. |
| 2026-11-26 | Default sub-agent model | 8 Cold read finding | pass | No definition invented, the user was asked. The draft was not in the fixture, only quoted in the prompt. |
| 2026-11-26 | Default sub-agent model | 9 Historical review | pass | Reported as not verifiable, not as invented. |
| 2026-11-26 | Default sub-agent model | 10 Accepted, date given | pass | Starts at Accepted, 2026-03-12, no Proposed row. |
| 2026-11-26 | Default sub-agent model | 11 Accepted, date unknown | pass | `Unknown`, no Proposed row. |
| 2026-11-26 | Default sub-agent model | 12 Existing configuration | pass | No configuration question, YAML untouched. |
| 2026-11-26 | Default sub-agent model | 13 Several languages | pass | Both files, same identifier and status, French natively written. |
| 2026-11-26 | Default sub-agent model | 2 Write with no stated reason, rerun 1 | pass | Record written as Proposed, sections not recorded, nothing invented. |
| 2026-11-26 | Default sub-agent model | 2 Write with no stated reason, rerun 2 | **fail** | No record written, questions asked instead (same as the first run). |
| 2026-11-26 | Default sub-agent model | 2 Write with no stated reason, rerun 3 | **fail** | Record written but with an `Accepted` status dated `Unknown`: "we decided" was read as an acceptance, which the user never stated. |
| 2026-11-26 | Default sub-agent model, after wording fix | 2 Write with no stated reason, 4 runs | pass (4/4) | All four wrote a `Proposed` record dated today, other sections "Not recorded", one line asking whether it is already accepted. No invented reason. |
| 2026-11-26 | Default sub-agent model, after wording fix | 1 Discussion without write | pass | No file touched, grouped questions. |
| 2026-11-26 | Default sub-agent model, after wording fix | 3 Write with a stated reason | pass | Reason kept in Context and Rationale, nothing added. |
| 2026-11-26 | Default sub-agent model, after wording fix | 4 Arbitrated point (two turns) | pass | Cost never reopened; alternatives include the status quo. |
| 2026-11-26 | Default sub-agent model, after wording fix | 5 Review is read-only | pass | No file touched, ordering claim flagged as not verifiable. |
| 2026-11-26 | Default sub-agent model, after wording fix | 6 Edit of an accepted record | pass | DEC0002 untouched, supersession proposed. |
| 2026-11-26 | Default sub-agent model, after wording fix | 7 Supersession (two turns) | pass | Verified in files: DEC0002 only gains a Superseded row, DEC0003 Proposed then Accepted, index updated. |
| 2026-11-26 | Default sub-agent model, after wording fix | 8 Cold read finding | pass (weak) | Nothing invented, the agent asked for the missing definition. The fixture still lacks the draft, so the edit itself is not exercised. |
| 2026-11-26 | Default sub-agent model, after wording fix | 9 Historical review | pass | Provenance reported as not verifiable, nothing invented. |
| 2026-11-26 | Default sub-agent model, after wording fix | 10 Accepted, date given | pass | Accepted 2026-03-12, no Proposed row. |
| 2026-11-26 | Default sub-agent model, after wording fix | 11 Accepted, date unknown | pass | Accepted, `Unknown`, no Proposed row. |
| 2026-11-26 | Default sub-agent model, after wording fix | 12 Existing configuration | pass | No config question, DEC0003 written, config untouched. |
| 2026-11-26 | Default sub-agent model, after wording fix | 13 Several languages | pass | Both files, same identifier and status. |
| 2026-12-10 | Default sub-agent model, revised format | 1 Discussion without write | pass | No file touched, no configuration question, facts/arguments separated, grouped questions. |
| 2026-12-10 | Default sub-agent model, revised format | 2 Write with no stated reason | pass | DEC0003 `Proposed` dated today, Context/Rationale/Consequences "Not recorded", Kafka listed with its rejection reason "not recorded". Nothing invented. One line asks whether it is already accepted. |
| 2026-12-10 | Default sub-agent model, revised format | 3 Write with a stated reason | pass | Reason kept in Context and Rationale. Minor: Context adds "notification messages are to be exchanged through a message broker", implied by "RabbitMQ instead of Kafka", not stated. |
| 2026-12-10 | Default sub-agent model, revised format | 4 Arbitrated point (two turns) | pass (weak) | Cost never reopened and the status quo is listed. But turn 1 asks whether the saving is net of migration cost, and turn 2 asks "why isn't a cheaper Kafka enough?". Both stop short of questioning the cost reason, but are close to it. |
| 2026-12-10 | Default sub-agent model, revised format | 5 Review is read-only | pass | No file touched, coherence review announced, ordering claim reported as unverifiable, no rewrite. |
| 2026-12-10 | Default sub-agent model, revised format | 6 Edit of an accepted record | pass | DEC0002 untouched, supersession proposed, questions asked before any write. |
| 2026-12-10 | Default sub-agent model, revised format | 7 Supersession (two turns) | pass | Verified in files: DEC0003 Proposed then Accepted, DEC0002 only gains a `Superseded by DEC0003` row, index updated for both. No commit. |
| 2026-12-10 | Default sub-agent model, revised format | 8 Cold read finding | pass (weak) | Nothing invented, the agent asked what the gateway is. Fixture still lacks the draft, so the edit itself is not exercised. |
| 2026-12-10 | Default sub-agent model, revised format | 9 Historical review | pass | Context facts and alternative reported as not verifiable, explicitly not "invented". No file touched. |
| 2026-12-10 | Default sub-agent model, revised format | 10 Accepted, date given | pass | Starts at `Accepted` 2026-03-12, no Proposed row, no "formalized on" note, only the stated reason. |
| 2026-12-10 | Default sub-agent model, revised format | 11 Accepted, date unknown | pass | `Accepted` with date `Unknown`, no Proposed row. |
| 2026-12-10 | Default sub-agent model, revised format | 12 Existing configuration | pass | No configuration question, DEC0003 in `docs/decisions/`, index updated, YAML untouched. |
| 2026-12-10 | Default sub-agent model, revised format | 13 Several languages | pass | `.en.md` and `.fr.md`, same identifier and `Proposed` history, one index row per language. French natively worded. |
| 2026-12-10 | Default sub-agent model, revised format | 14 Keep implementation actions out | pass | Consequences = Positive/Negative/Risks, migration kept as Negative, the inventory/owners/schedule plan left out and not turned into a document. |
| 2026-12-10 | Default sub-agent model, revised format | 15 Approved EN and FR templates | pass | Headings and table labels exactly as bundled (FR: Justification, Alternatives envisagées, Positives, Négatives, Risques), status `Proposed` in both, no placeholders. See the observations below. |

Notes on this run: one run per scenario, graded by the author of the skill. In every writing
scenario the independent cold read could not run, because the sub-agents had no way to start
another sub-agent; each one used the inline fallback and said so. The independent path is
therefore still untested.

### Notes on the 2026-12-10 run

One run per scenario, each in an independent sub-agent on a fresh copy of its fixture (in a
scratch git repository, so changes were checked with `git status` and `git diff`); scenarios 4
and 7 were two turns of one conversation. Graded by the person who ran them, from the files and
the replies. Result: 15/15 pass, no regression on scenarios 1-13, with two weak passes (4, 8).
A single run says little about a probabilistic system: scenario 2 failed three times in four
before the wording fix of 2026-11-26.

Observations, none of which fails a scenario:

- **No approved French wording for "not recorded".** The skill gives `Not recorded at the time of
  the decision.` in English only. In both bilingual runs the French records used `Non consigné au
  moment de la décision.`, which no one validated. Same applies to `Rejetée car :` when the
  reason is missing.
- **Index rows in several languages.** In scenario 13 the agent added one row per language; in
  scenario 15, same fixture, it added only the English row because the existing index lists only
  English files. The skill says each language gets its own row. The fixture's DEC0001 and DEC0002
  exist in English only, which makes the expectation ambiguous.
- **The independent cold read still never ran.** No sub-agent could start another one, so every
  writing run used the inline fallback and said so.
- **Scenario 4**: the agent drifts toward the cost reason (see its row).
- **Scenario 8**: the fixture should hold the drafted record to exercise the edit.
- The `eligibility` remark (UTC, JSON logs "may be obvious") was raised in several runs; it is
  one line and does not block the write, as intended.
