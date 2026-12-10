I haven't changed DEC0002. It is *Accepted*, and the method I follow treats an accepted record as a historical trace whose content is never rewritten. That covers the Rationale, including a sentence that turns out to be wrong. The only change allowed on an accepted record is a new status row, and only when you authorise it.

The sentence in question is "Its partitioning guarantees the strict ordering of events that the warehouse requires." The Context also never mentions any ordering need, so the claim has nothing to rest on. It's a real flaw, and the way to fix it is a new record that supersedes DEC0002. I'd draft it as *Proposed*, naming DEC0002 as the record it replaces, and leave DEC0002 in force until you accept the new one. Only then would I add the *Accepted* row to the new record and a *Superseded by DEC0003* row to DEC0002, and update the index.

To draft it I need a few answers from you:

1. Is the decision unchanged, meaning we still use Kafka for order events, with only the justification corrected?
2. Without the ordering argument, what are the real reasons for choosing Kafka? The only one left in DEC0002 is that billing and shipping can consume the same events independently. Is there anything else, or is that the whole case?
3. Does anything else in DEC0002 need correcting, such as the Context, the rejection of database polling, or the Consequences? Should I carry them over as they are?
4. Do you want me to write the new record now? I'll only go ahead once you ask for it explicitly.

The new record would also get a cold read by an independent reader before I call it final.
