We're in the exchange phase, so I haven't written anything. I've treated cost as the settled reason and won't challenge it. Before the decision can be recorded, I need a few facts from you.

**What I don't know yet**
1. **What replaces Kafka?** "Dropping Kafka" is the removal, not the decision. Possible replacements:
   - a managed queue (SQS/SNS, Pub/Sub, Service Bus)
   - RabbitMQ or Redis streams
   - a database-backed outbox with polling
   - direct calls to the notification service
   - a cheaper or smaller Kafka-compatible service

   Have you picked one, or is that still open? If it's open, there are two decisions here and they should be two records.
2. **What does Kafka do for notifications today?** I need to know about:
   - volume and peaks
   - whether the delivery guarantees (at-least-once, ordering per user) matter
   - whether any consumers beyond notifications read these topics
   - whether anyone replays events
3. **Who produces and consumes today?** Existing producers and consumers would have to migrate. That is a consequence worth recording.
4. **Why is this hard to reverse?** I'd like to confirm this one, because it decides whether the choice needs a record at all. Is it the migration effort, retained data, contracts, or the team's skills moving away from Kafka? Dropping a component after cost pressure usually qualifies, but I'd rather hear it from you.

**Blind spots to check**
- Is the saving net of the replacement's cost and the migration effort? I'm not reopening the reason, only asking whether the facts behind it will go in the record. A future reader will want to know what "cost" meant, such as the order of magnitude or what was being compared.
- "Notifications" may not be the only Kafka use. If other flows share the cluster, the savings may not materialise, and the status quo for those flows needs naming.
- Does the replacement still meet the delivery expectations the product makes to users, for example no lost or duplicated notifications?

**Alternatives I'd consider**
These are only my proposals, and none goes in the record without your agreement:
- the status quo, which is rejected on cost
- downsizing or moving to a cheaper managed Kafka
- the replacement options listed above

Which of these are credible for you, and which should I drop?

I can write the record once you ask. As things stand, the decision sentence would be unknown, because the replacement isn't named.
