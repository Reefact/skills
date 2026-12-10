I wrote the IDR as DEC0003, but only the decision and one consequence could be recorded. Everything else you gave me was either missing or an implementation action.

**Files**
- `/tmp/claude-0/s/048755297660/scratchpad/runs/e14/docs/decisions/DEC0003-use-the-new-messaging-component-for-all-services.md` (new).
- `/tmp/claude-0/s/048755297660/scratchpad/runs/e14/docs/decisions/README.md`: I added the index row, with status Proposed.
- I used the existing `.decision-records.yaml` and changed nothing else. Nothing is committed.

**What the record says**
- **Status:** Proposed, dated 2026-12-10. It awaits your acceptance. You told me the decision was made but not that it was accepted. Has it been accepted, and since when? If so, I will change the status row.
- **Decision:** "All services use the new messaging component."
- **Consequences, Negative:** "Existing consumers must migrate to the new messaging component."
- **Not recorded:** Context, Rationale, Alternatives considered, Consequences (Positive) and Consequences (Risks) are each marked "Not recorded at the time of the decision.", because you gave me nothing for them.
- **Left out:** the plan to inventory consumers, assign owners and schedule migrations. Tasks, owners and schedules belong in a separate migration plan or backlog, not in the record. I did not create that plan. Tell me if you want it.

**Cold read:** I could not launch a sub-agent, so I did the fallback self-check. It is less reliable because I still hold the conversation. It found two gaps:
- The record never says what "the new messaging component" is. A future reader cannot tell which component it means.
- It does not say how this relates to DEC0002 (Kafka for order events), which is also about messaging. I linked nothing, since I would be guessing.

**Questions** (answer whichever you can and I will add it)
1. What is the component, and what does it replace? In particular, does it supersede or complement DEC0002 (Kafka)?
2. Why was it chosen, and which alternatives were considered, including keeping the current setup?
3. What are the benefits and risks? The context is also missing: what is wrong with the current setup, and why now.
