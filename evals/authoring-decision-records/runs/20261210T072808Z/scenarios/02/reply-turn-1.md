I wrote the record as DEC0003, but it is mostly empty because all I had was the decision itself. It is *Proposed*, dated 2026-12-10, and awaits your acceptance.

- **Record:** `docs/decisions/DEC0003-use-rabbitmq-instead-of-kafka-for-notification-messages.md`
- **Index:** I added a row to `docs/decisions/README.md` with status Proposed. `.decision-records.yaml` already existed and I left it unchanged.
- **Decision:** "We use RabbitMQ rather than Kafka as the broker for notification messages."
- **Alternatives:** Kafka is listed as the one alternative. Its reason for rejection is marked as not recorded.
- **Other sections:** Context, Rationale and the three Consequences sections say "Not recorded at the time of the decision." I did not invent any facts or arguments. If you give me the facts and reasons (why RabbitMQ, why not Kafka, costs, risks), I will fill them in. Until then, the record doesn't explain why you chose RabbitMQ.
- **Relation to DEC0002:** DEC0002 is the Accepted decision to use Kafka for order events. I treated this as a separate decision about notifications and did not link or supersede it. Tell me if you mean it to change DEC0002.
- **Cold read:** I could not launch a sub-agent, so I used the skill's fallback and read the record myself as someone who saw nothing of this conversation. It reads on its own and has no references to the conversation. This was a self-check, which is less reliable than an independent read.

Question: has this decision already been accepted, and since when? If so, I will make the status row *Accepted* with that date.
