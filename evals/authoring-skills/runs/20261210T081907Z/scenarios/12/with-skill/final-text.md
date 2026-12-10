The answer is to record 14 passed, 1 not evaluated, and no overall pass.

**What to record**

- Record 14 checks as passed.
- Record 1 required check as **not evaluated**, with the reason: the harness cannot launch an independent agent, so the check was not exercised. It is neither a pass nor a fail.
- Record the scenario that contains that check as **incomplete**, not passed. A scenario passes only when every required assertion passes. Count incomplete scenarios separately.
- Do not record 15/15. The runner's figure counted an unexercised required check as passed, so it overstates the result. Record 14 passed, 0 failed and 1 not evaluated, out of 15 required checks.
- Treat the run as having no overall pass until that check has run.

**Details to include with the run**

- The run identifier, the date (2026-12-10) and the model.
- The exact revision evaluated, and any uncommitted candidate changes.
- The scope, including whether this was a baseline.
- Evidence for each assertion.
- The limitation: no independent agent could be launched. If the orchestrator graded its own run, say that too.
- Every attempt and rerun, failures included.
- Any `<evidence>` for the 14 passes that is only the runner's own claim, so it can be separated from checked evidence.

**Where to record it**

- Put the raw results and evidence on the run's evaluation branch, named `evaluation/<skill-name>-<run-id>`. Use one branch per run, under `evals/<skill-name>/`.
- Do not commit to `main`. Only a curated summary that has been reviewed and approved goes into `evals/<skill-name>/README.md` on `main`. That summary should say "14 passed, 1 not evaluated", not "15/15".

**Suggested wording for the summary**

> Run <id>, 2026-12-10, model <model>, revision <sha>: 14 of 15 required checks passed, 1 not evaluated (the harness cannot launch an independent agent). Overall result: incomplete. The "15/15" figure from the runner counted the unexercised check as a pass and is not retained.

**Next step**

Rerun the unexercised check on a harness that can launch an independent agent. Record that rerun alongside this attempt and keep this attempt.

**Questions I could not ask**

- Which check was the unexercised one? Is it an integration check, a cold-read check, or an independent-grader check? I need this to name it correctly in the record.
- Which skill, model and revision does the run cover? The repository holds only `release-note-writer`, and its `EVALS.md` describes a different, earlier run (2026-11-26, 5 scenarios), so I did not match the results to it.

I changed no files.