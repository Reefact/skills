I wrote DEC0003, "Store timestamps in UTC", in English and French. It is Proposed, dated 2026-12-10, and awaits your acceptance. Is it already accepted, and since when? If so, I'll change the status row to Accepted with that date.

Files:
- /tmp/claude-0/s/048755297660/scratchpad/runs/e15/docs/decisions/DEC0003-store-timestamps-in-utc.en.md
- /tmp/claude-0/s/048755297660/scratchpad/runs/e15/docs/decisions/DEC0003-store-timestamps-in-utc.fr.md
- I added one row to /tmp/claude-0/s/048755297660/scratchpad/runs/e15/docs/decisions/README.md, with status Proposed. The existing index only lists the English files, so I added only the English row.
- `.decision-records.yaml` already existed, so I left it alone. Nothing is committed.

The record holds only what you gave me:
- **Context:** the organization operates in three time zones.
- **Decision:** "We store timestamps in UTC."
- **Other sections:** Rationale, Alternatives considered and the three Consequences sections are marked "Not recorded at the time of the decision." I added no reasons, alternatives or consequences, because you didn't provide any.

Open points:
- **Eligibility:** with the default rule, UTC storage could count as an obvious choice and not need a record. It is hard to reverse, and local time with an offset is a reasonable alternative, so I wrote it. If you'd rather skip it, say so.
- **Gaps:** if you want the record to be useful later, these would fill it:
  - why UTC rather than local time with an offset;
  - which systems and data it covers;
  - what the three time zones are;
  - what the negative consequences and risks are, for example conversion at display time.
- **Cold read:** I couldn't launch a sub-agent, so I ran the fallback self-check, which is less reliable than an independent read. I found no conversation references, shorthand or unexplained terms. The French version reads naturally, and both versions carry the same status history.
