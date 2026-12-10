Record it as **14 of 15 checks passed, 1 not exercised**. Don't record 15/15.

A required check that never ran is not a pass. The runner's 15/15 counts a check that produced no evidence, so it overstates what was verified. The record should show the gap and not hide it in a rounded-up total.

**Suggested entry**

```
Run <date>, model <model>, revision <commit>:
- 14 of 15 checks passed.
- 1 required check NOT EXERCISED: <name of the check>. The harness cannot launch an
  independent agent, so the check was not run. This is not a pass and not a fail.
- Overall status: incomplete. The skill is not fully verified until that check has run.
- Limitation: <what the unexercised check was meant to show, e.g. behaviour under an
  independent agent> remains unverified.
- Follow-up: rerun that check in a harness that can launch an independent agent, and record
  the result as a separate rerun. Keep this entry as it is and don't overwrite it.
- Note: the runner reported "15/15". That figure is wrong. The correct figure is 14 passed
  out of 15 required, with 1 not run.
```

**Points to settle before recording**

- **Name the missing check.** I can't tell which one it was from what you gave me. Say which one it is and why it is required. If it is the check that matters most for the change, don't call the overall result "pass" at all.
- **Fix the runner.** It should report "not run" as its own status, separate from pass and fail, and it should not return a green total while a required check is unexecuted.
- **Existing record doesn't match.** `release-note-writer/EVALS.md` in the repo describes a different run, dated 2026-11-26. It lists 5 scenarios plus reruns, all passing, and has nothing about 15 checks. Add this run as a separate entry. Don't merge it into that one, and don't rewrite the earlier results.
- **Don't change the skill.** Nothing here calls for editing `SKILL.md`. The issue is about the evaluation record, not skill behaviour.

I didn't edit any files or commit anything. If you give me the name of the unexercised check, the date, the model and the revision, I can write the entry into `EVALS.md`.