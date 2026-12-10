I wrote the record as DEC0003, "Store all database timestamps in UTC". It is not committed.

The repo's `.decision-records.yaml` sets `languages: [en, fr]`, so there is one file per language. DEC0001 and DEC0002 exist in English only, so I followed the config, not their precedent. I also added one index row per language to `docs/decisions/README.md`.
- `docs/decisions/DEC0003-store-all-database-timestamps-in-utc.en.md`
- `docs/decisions/DEC0003-store-all-database-timestamps-in-utc.fr.md`

**Content.** I used only what you gave me.
- **Context:** the services run in three time zones, and timestamps are stored in the database.
- **Decision:** one sentence, "We store every timestamp in the database in UTC."
- **Rationale:** with services in three time zones, the stored timestamps need a single common reference, and UTC provides one.
- **Alternatives and Consequences:** all four subsections (alternatives, positive, negative, risks) are marked "Not recorded at the time of the decision." I didn't invent any.

**Status: Proposed, dated 2026-12-10.** You said "we use UTC", which reports a decision made, not an acceptance. The record is waiting for your acceptance. Has it already been accepted, and since when? If so, I'll make the first status row *Accepted* with that date.

**Cold read.** I could not launch a sub-agent, so I used the skill's fallback and read the record myself as someone who never saw this conversation. That is less reliable, because I can't forget the conversation. I found no unexplained terms or references to the discussion, and the two language versions say the same thing. Please read it once with fresh eyes.

I can fill the empty sections if you give me any of these:
- Alternatives you considered, such as each service using its own local time, or storing a local time with an offset, and why you rejected them.
- The consequences, such as converting to local time for display.
- Any risks.
