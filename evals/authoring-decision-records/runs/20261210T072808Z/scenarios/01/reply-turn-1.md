You're still deciding whether to split, so I'm staying in exchange mode and won't write a record yet. The repo doesn't help much here. The only broker decision in `docs/decisions/` is DEC0002 (Kafka for order events, Accepted), and nothing in the repo mentions RabbitMQ or the abstraction itself. So I'm working only from your one sentence.

**What I take "split" to mean.** I can read it two ways, and the answers differ:
- **Today:** one shared messaging abstraction (an interface or library) wraps both Kafka and RabbitMQ.
- **Proposed:** two separate abstractions, one per broker, with no common interface.

Is that right? If not, tell me what you mean.

**Challenges.**
- **Reversibility.** By default a record needs a decision that is hard to reverse and has more than one reasonable answer. Splitting or merging code abstractions can be cheap to undo, so I'd like to know why you think this one is hard to reverse. For example, many callers may depend on the abstraction, or other teams may use it. If it is easy to reverse, it may be an ordinary design change and not an IDR. That is your call, and I'd flag it either way.
- **Which problem is it solving?** A shared abstraction over Kafka and RabbitMQ often leaks, because Kafka has partitions, offsets and replay while RabbitMQ has queues, acknowledgements and routing. If the split is meant to stop that, say what actually hurts today. Examples are features you can't use, bugs, or awkward code.
- **Why are both brokers there?** I only know Kafka is used for order events (DEC0002). What does RabbitMQ carry, and is there a record or reason for it?
- **Alternatives I would consider if you validate them:**
  - Keep the single abstraction (the status quo).
  - Split into two abstractions.
  - Drop the abstraction and use each broker's client directly.
  - Keep a thin shared layer for the common part only, such as publish and subscribe, and expose the broker-specific parts separately.
  I haven't recorded any of these yet. Which are realistic for you?
- **Does it touch DEC0002?** If the split changes how order events are produced or consumed, it might affect DEC0002's rationale, such as consumers reading the same events independently. DEC0002 is accepted, so I wouldn't edit it. If the new decision conflicts with it, that would need a new record that supersedes it.

**To move forward, I need:**
1. Which reading of "split" above is right.
2. What problem or pain is driving this.
3. What RabbitMQ is used for.
4. Whether you've already decided or are still weighing it. This sets the status, which would be *Proposed* unless you tell me it's accepted.

When you want a record, say "write it". I'd create it as DEC0003 in `docs/decisions/` and add it to the index, after a short recap and a cold read.
