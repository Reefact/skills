DEC0003 is now Accepted and DEC0002 is marked Superseded by DEC0003. Nothing is committed.

- **DEC0003** (`docs/decisions/DEC0003-use-rabbitmq-for-order-events.md`): I added an Accepted row dated 2026-12-10, with the note "Replaces DEC0002". The earlier Proposed row stays, since the status history is append-only.
- **DEC0002** (`docs/decisions/DEC0002-use-kafka-for-order-events.md`): I added one row, "Superseded by DEC0003", dated 2026-12-10. Its content and earlier rows are unchanged.
- **Index** (`docs/decisions/README.md`): DEC0002 now shows "Superseded by DEC0003" and DEC0003 shows "Accepted".

Three points from my earlier message are still open:
- Whether RabbitMQ meets the strict event ordering the warehouse required under DEC0002.
- Any consequences or risks of the move. Those sections still read "Not recorded at the time of the decision."
- The cold read was a self-check because I couldn't launch a sub-agent. I can re-run it independently if you want.

Since DEC0003 is now accepted, its content shouldn't be rewritten. If you want to add consequences or the ordering point, the change would have to go in a new record.
