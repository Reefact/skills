I wrote the record as DEC0003 and added it to the index.

- **Files:** `docs/decisions/DEC0003-use-structured-json-logs.md`, plus a new row in `docs/decisions/README.md`. Both are in the working tree, and nothing is committed. I used the existing `.decision-records.yaml` unchanged.
- **Status:** it starts as `Accepted`, with the date `Unknown`, because you said it was accepted but not when. I didn't create a `Proposed` row or guess a date. If someone finds the date, a later change can fix that row.
- **Decision:** "We emit our logs as structured JSON."
- **Context and Rationale:** these hold only what you told me. The log aggregator only indexes JSON, so logs must be JSON to be indexed by it.
- **Not recorded:** Alternatives considered and all three Consequences sections say "Not recorded at the time of the decision." I didn't add anything you hadn't given me. If you want, tell me the alternatives (for example, plain-text logs) and the trade-offs, and I'll add them in a new pass.
- **Eligibility:** under the default rule, a decision is recorded only if it is hard to reverse and has more than one reasonable answer. This one follows almost directly from the aggregator constraint, so it is borderline. I wrote it because you asked. If you'd rather not keep it, delete the file and the index row.
- **Cold read:** I couldn't launch a sub-agent here, so I ran the skill's fallback and read the record as someone who never saw this conversation. It's a self-check, less reliable than an independent read, because I can't forget the conversation. I found no conversation references, coined terms or unexplained notions. The record is thin, but it stands on its own.
