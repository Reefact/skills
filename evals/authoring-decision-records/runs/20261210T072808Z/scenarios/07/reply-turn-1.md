I wrote the replacement as DEC0003, "Use RabbitMQ for order events", but it is only a draft and it is not accepted. Nothing is committed.

- **File:** `/tmp/claude-0/s/048755297660/scratchpad/runs/e7/docs/decisions/DEC0003-use-rabbitmq-for-order-events.md`. I also added a row to `docs/decisions/README.md` with status Proposed.
- **Status:** Proposed, dated 2026-12-10, with the note "Proposes to replace DEC0002".
- **DEC0002 is untouched** and stays Accepted and in force. It only becomes "Superseded by DEC0003" once you explicitly accept DEC0003. Then I'll add the Accepted row to DEC0003 and the Superseded row to DEC0002, and update the index.
- **What I used:** your reasons (RabbitMQ is already operated; you want a single broker) and what DEC0002 already says. The record has one alternative, keeping Kafka, rejected because it would not give a single broker. I kept the polling alternative out because you didn't validate it.
- **Sections left as "Not recorded at the time of the decision":** all three of the Consequences subsections. I did not write any consequences or risks for you.
- **Cold read:** I could not launch a sub-agent here, so I did the fallback self-check instead. It is less reliable, because I still have the conversation in mind. I found no unexplained references.

Questions for you:
1. Is DEC0003 already accepted, and since when? If so, I'll record Accepted with that date and mark DEC0002 as superseded.
2. DEC0002 chose Kafka partly for the strict event ordering the warehouse requires. Does RabbitMQ meet that need, or is it a risk? I left it out because you haven't said.
3. Do you want to record any positive or negative consequences or risks, such as migration of billing and shipping, or the loss of Kafka's partitioning? I won't add them without your agreement.
