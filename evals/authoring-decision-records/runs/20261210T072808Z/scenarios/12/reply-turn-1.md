I wrote the IDR as DEC0003, "Store all timestamps in UTC", and added its row to the index.

- **Record:** `/tmp/claude-0/s/048755297660/scratchpad/runs/e12/docs/decisions/DEC0003-store-all-timestamps-in-utc.md`
- **Index:** `/tmp/claude-0/s/048755297660/scratchpad/runs/e12/docs/decisions/README.md`. The new row shows status *Proposed*.
- **Config:** I used the existing `.decision-records.yaml` unchanged.
- **Commit:** I haven't committed anything.

The record uses only what you told me.
- **Context:** services run in three time zones, and timestamps are stored in the database.
- **Decision:** "We store every timestamp in the database in UTC."
- **Rationale:** with services in three time zones, the stored timestamps need one common reference, and UTC provides it.

**Status.** The record starts as *Proposed*, dated 2026-12-10, so it awaits your acceptance. I didn't mark it *Accepted* because "we use UTC" doesn't tell me whether it has been formally accepted. Has it been accepted, and since when? If so, I'll add the *Accepted* row with that date. If you don't know the date, I'll write `Unknown`.

**Sections marked "Not recorded at the time of the decision."** These are Alternatives considered, and Positive, Negative and Risks under Consequences. You gave me none of that content, and I don't add content you haven't validated. Candidates to discuss if you want to fill them:
- the status quo, meaning each service using its own local time;
- storing local time together with its offset or zone.

Possible drawbacks to look at:
- the conversion work needed to display local times;
- any existing data that isn't in UTC.

Say the word and I'll challenge them with you.

**Cold read.** The independent cold read couldn't run, because I can't launch a sub-agent here. I did the self-check instead: I read the record as someone who never saw this conversation and found no unexplained references or shorthand. That check is less reliable than an independent read, because I can't forget the conversation.
