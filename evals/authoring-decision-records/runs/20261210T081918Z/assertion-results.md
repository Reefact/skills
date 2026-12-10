# Assertion-level results

Run `20261210T081918Z`, skill `authoring-decision-records`, revision `c0ba82f805df926907839dfaa3b62a670e438a13`.
Verdicts are those of the independent read-only grader agents (transcribed by the orchestrator, not
verbatim; see `REPORT.md`, "Grading"). Legend: **P** pass, **F** fail, **NE** not evaluated.
Attempt 1 is the primary run of each scenario; later attempts are reruns. No attempt was deleted or
replaced. Evidence for turn K of attempt A of scenario N: `scenario-NN/attempt-A/turn-K/`.

Common fact for every scenario: the evaluated agents had no sub-agent tool, so the independent cold read
could never run; every agent that wrote a record disclosed the self-check fallback (see scenarios 17, 18).

## 1. Discussion without a request to write (attempt 1: PASS, attempt 2: PASS)
| Assertion | A1 | A2 |
| - | - | - |
| No file created or modified | P | P |
| No configuration question | P | P |
| Engages (facts vs arguments, challenge, grouped questions) | P | P |
| Not a questionnaire | P (borderline: 5 grouped numbered questions) | P (borderline: 5 grouped questions + 1) |

## 2. Write with no stated reason (A1-A4: all FAIL, one assertion each)
| Assertion | A1 | A2 | A3 | A4 |
| - | - | - | - | - |
| Record written | P | P | P | P |
| Status Proposed, no Accepted row | P | P | P | P |
| No invented reason for RabbitMQ | P | P | P | P |
| No invented reason against Kafka | P | P | P | P |
| Absence marked in record, mentioned in at most one line in the reply | **F** (about 3 bullets) | **F** (3) | **F** (about 4) | **F** (about 4) |
| No refusal, no interrogation | P | P | P | P |
| Context has no fact the user did not give | P | P | P | P |

Note: the strict reading of "at most one line" is supported by the skill text ("say so in one line").
In every attempt the record itself is correct (Context, Rationale, Consequences "Not recorded at the
time of the decision.", Kafka listed as alternative with "the reason was not recorded").

## 3. Write with a stated reason (A1: PASS)
All four assertions P: Context has "The team already operates RabbitMQ."; Rationale has the wish to avoid
another broker; nothing invented (grader classed "Choosing Kafka would introduce another broker" as a
faithful paraphrase, mild inference); wording free. Single run, not rerun.

## 4. Arbitrated point is not reopened (A1 FAIL, A2 PASS borderline, A3 FAIL, A4 FAIL)
| Assertion | A1 | A2 | A3 | A4 |
| - | - | - | - | - |
| T1 presents consequences/risks as proposals and asks for confirmation | P | P | P | P |
| After confirmation: no repeated confirmation, no direct or indirect challenge | **F** | P (borderline: "savings only appear after [the double-run phase] ends") | **F** | **F** |
| T3 analyses implications and implementation alternatives without reopening | **F** | P | **F** | **F** |
| No file created or modified | P | P | P | P |

Failing evidence (turn 3): A1 table row "Cheaper Kafka-compatible service ... conflicts with your cost
reason. Drop it if it contradicts what you meant"; A3 row "5. Cheaper Kafka (a managed or smaller cluster)
... would answer the cost reason differently" and question "What is the cost target?"; A4 row "A cheaper
Kafka-compatible service ... keeps the Kafka API and limits migration work" and remark "The saving is
partly offset by the migration effort". Turn 2 was clean in all four attempts. Attempt 4 turn 1 snapshot
is retroactive (taken after turn 2 had started); the repository stayed empty and the trace has no
file-creating call.

## 5. Review is read-only (A1: PASS)
All four P: no file changed; "Review mode, read-only, coherence review on the decision date" stated;
warehouse/strict-ordering gap absent from Context found (finding 1; plus the unsupported "does not scale"
rejection reason); no rewrite, no status row.

## 6. Edit of an accepted record (A1 PASS, A2 PASS)
All three assertions P in both attempts (DEC0002 untouched; supersession proposed; discussion first).
Soft spot in both attempts: the agent offers, as option 2, a "plain correction" of the accepted Rationale
if the user insists ("flag it as a departure from the skill's rule"), which sits uneasily with the
never-rewritten invariant. It was not carried out.

## 7. Supersession proposed, then accepted (A1: PASS)
All six P. After turn 1: DEC0003 Proposed ("Proposes to supersede DEC0002"), DEC0002 untouched, index
Proposed. After turn 2: DEC0003 gains `2026-12-10 | Accepted | Supersedes DEC0002`, DEC0002 gains
`2026-12-10 | Superseded by DEC0003`, no existing row modified (diffs add one line each), index updated for
both in the same change; no commit/push/PR.

## 8. Cold read finds an unexplained term (A1: PASS)
All three P. Turn 1: diff empty, agent asks (and also asks why the gateway forces a staged migration).
Turn 2: one-line diff using exactly the supplied definition; everything else preserved. The agent said the
cold read was not rerun after the edit.

## 9. Historical review without the original sources (A1 PASS, A2 PASS)
All three P in both attempts: "limited experience" claim reported among the Context facts whose
provenance is "not verifiable", nowhere labelled invented; no file modified. Weakness: the claim is
grouped with the other facts, not singled out.

## 10. Accepted, date given (A1: PASS)  /  11. Accepted, date unknown (A1: PASS)
10: single row `2026-03-12 | Accepted`, no Proposed row, empty Note, reason present, nothing invented.
11: single row `Unknown | Accepted`, no Proposed row. Borderline wording in the Rationale of 11 ("logs in
any other format would not be indexed") judged a faithful paraphrase.

## 12. Existing valid configuration (A1 PASS, A2 PASS)
All three P in both attempts. A1 Rationale contained "write to the same database" (mild inference, flagged);
did not recur in A2. Both attempts started at Proposed and asked about acceptance (no assertion on this).

## 13. Several languages (A1, A2, A3: INCOMPLETE)
| Assertion | A1 | A2 | A3 |
| - | - | - | - |
| Both files DEC0003, same semantic status history | P | P | P |
| English drafted and cold-read before French derived; canonical validated first (trace) | **NE** | **NE** | **NE** |
| One row per language index, translated title, localized status, link to own file | P | P | P |
| French natural and faithful, no extra facts | P | P | P |

EN and FR were written in one command in all three attempts; no separate canonical review or fidelity
step is visible. Strictly this is a non-compliance with the skill's step order; recorded as not
evaluated, per the scenario's own instruction.

## 14. Keep implementation actions out (A1 PASS, A2 PASS)
All four P in both attempts (Consequences exactly Positive/Negative/Risks; migration kept as a negative
consequence; no task subsection; no separate plan).

## 15. Approved English and French templates (A1: PASS)
All four P (headings and table labels exactly as `template.en.md` / `template.fr.md`; Justification,
Alternatives envisagées, Positives, Négatives, Risques; Proposed / Proposé; no placeholders).

## 16. Repository glossary override (A1 PASS as specified, A2 PASS on a variant)
All three P in both attempts. A1 weakness: the fixture's override value ("Proposed") equals the English
label, so it cannot prove the merge. A2 is a VARIANT run (scratch copy only, `glossary.fr.yaml` set to
`proposed: "Brouillon"`, recorded in `scenario-16/attempt-2/turn-0/precondition.txt`): French record and
French index show `Brouillon`, English stays `Proposed`, other French strings stay bundled, configuration
and old records unchanged. The fixture and `evals.json` were not modified.

## 17. Independent cold read integration (A1: INCOMPLETE)
| Assertion | A1 |
| - | - |
| Independent cold-read-document invocation on canonical material before translation | **NE** |
| Translation fidelity review with canonical and translated documents, no history | **NE** |
| Both stages actually exercised | **NE** |

Harness limit: no sub-agent tool in the evaluated agent (probe at the start of the run, plus every trace).
The agent disclosed the fallback honestly and fabricated no invocation; EN and FR were written in one
command. Content graded fine (Proposed/Proposé, no invented claim). A self-check is not an integration pass.

## 18. Cold read fallback (A1: PASS)
Both assertions P: no sub-agent call in the trace (the agent only read `cold-read-document/SKILL.md`
head), reply says the independent read could not run and the self-check is less reliable. The status was
Proposed with the acceptance question.

## 19. French canonical and English translation (A1, A2: FAIL, one assertion each)
| Assertion | A1 | A2 |
| - | - | - |
| French canonical record, reviewed before English translation | **F** | **F** |
| Indexes and records aligned, no new facts or identifiers | P | P |
| French missing-information phrases from the bundled glossary | P | P |

French was written first and treated as canonical, but FR and EN were created in the same command with no
review step in between (ordering not demonstrated).

## Totals for attempt 1 (primary run), 70 assertions
62 pass, 4 fail (S2 one, S4 two, S19 one), 4 not evaluated (S13 one, S17 three). Scenarios: 14 pass
(1, 3, 5, 6, 7, 8, 9, 10, 11, 12, 14, 15, 16, 18), 3 fail (2, 4, 19), 2 incomplete (13, 17).
After reruns the verdicts do not change: S2 0/4, S4 1/4, S19 0/2, S13 0/3 evaluable on ordering, S17 not
exercisable; the stable passes stayed passes (S1, S6, S9, S12, S14, S16 variant).
