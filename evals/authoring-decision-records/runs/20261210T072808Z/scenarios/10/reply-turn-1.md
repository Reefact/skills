I wrote the record as DEC0003, "Use structured JSON logs", in `/tmp/claude-0/s/048755297660/scratchpad/runs/e10/docs/decisions/DEC0003-use-structured-json-logs.md`. I also added a row to the index, `docs/decisions/README.md`. Nothing is committed.

- **Status:** Accepted, dated 2026-03-12, with no earlier Proposed row, since you said it was already accepted on that date.
- **Context:** the log aggregator indexes only JSON. That is the only fact you gave me.
- **Decision:** "We emit our logs as structured JSON."
- **Rationale:** logs in any other format would not be indexed, so JSON is what gets them indexed. It adds no new facts.
- **Alternatives, Consequences (positive, negative, risks):** these are marked "Not recorded at the time of the decision." I didn't invent anything you hadn't told me.

**Cold read:** I couldn't launch a sub-agent here, so I used the skill's fallback and read the record myself as someone who hadn't seen our conversation. It is a self-check, which is less reliable than an independent read. I found no unexplained references or shorthand. The record doesn't say which aggregator it is.

**Eligibility:** under the repository's default rule, a decision is recorded only if it is hard to reverse and has more than one reasonable answer. Here the aggregator's JSON-only limit may make the choice obvious, so the record might not qualify. I wrote it because you asked. Tell me if you'd rather drop it.

**Missing sections:** do you want to add any alternatives you considered, such as plain-text logs with a parsing step, or any consequences? I'd add only what you confirm.
