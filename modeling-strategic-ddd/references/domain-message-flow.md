# Domain Message Flow Modelling (DMFM)

Reference: DDD Crew [method and examples](https://github.com/ddd-crew/domain-message-flow-modelling/tree/59af1fa175967f266bcb0ecfc0d36c31e6e5e0d6), including resources/domain-message-flow.jpg, messages-and-contents.jpg, query-req-resp.png and time-dependent-message.png.

## Model first

Choose one concrete business scenario per diagram, not all potential branches in a process. Identify actors, bounded contexts and external systems involved; list messages in chronological order with sender, recipient, business name, relevant contents and type. Each message is a purposeful business interaction, not an implementation call. Commands ask for action (imperative); events report facts that happened (past tense); queries ask for information and include request and response. Use exact domain language and actual known data, not invented schemas. Separate alternate outcomes into separate scenario SVGs; practical target 5–9 messages when it fits, not a hard limit. Model timing only if material and known.

## Reference visual grammar

- Actor: recognizable person silhouette with label. Bounded context: labeled cloud outline. External/non-domain system: labeled cog/gear. Do not substitute three identical rectangles. Keep participants positioned so their exchange is easy to follow; this is a network of participants, not lifelines or a vertical process tree.
- Each ordered message has a directional **dashed arrow** from sender to recipient, with a separate adjacent colored rectangular message note, not a box inserted into the arrow as a process step. Number each message chronologically (prefer a circled number on the card); show the message name and visible type. Command blue, event orange/yellow, query green, adapted according to DS rules. Separate parallel/opposing connectors and keep cards associated with their arrow.
- Combined variant: same note contains order, message name/type and relevant contents. Split variant: colored name/order note and an adjacent neutral contents note, visibly paired. Use one variant consistently unless a deliberate exception is explained.
- Query: one interaction with explicitly visible request and response values/sections, not an event or command masquerading as response. If response unknown, say so. If time dependence is part of the facts, indicate clock/time rule next to the affected interaction; avoid inventing deadlines.
- Keep a visible legend. Numbering establishes the sequence; arrow direction establishes the sender/recipient. Do not interpret dashed arrows as proof of asynchronous transport. Do not add queue, REST, broker, persistence or orchestration details without evidence.

## Skill validation metadata

Root data-scenario names the concrete scenario. Participant group: data-role="participant", data-id, data-kind="actor|context|system". Each message card group: data-role="message", data-order (unique contiguous integer from 1), data-kind="command|event|query", data-from and data-to matching participant IDs. Each arrow element or group: data-role="connector", same data-order, data-from, data-to. Each message contents group uses data-role="contents" (for split variant associate it by data-order; combined is nested). Query card or its contents includes visible groups data-role="request" and data-role="response", associated with the same order. Metadata is supplementary; the visual itself must carry the meaning. The supplied SVG is a small illustrative combined variant.

## Review

Confirm exact scenario count, participant silhouettes, direction of every arrow, numbered separate notes, type and payload accuracy, query request/response, no extra facts, no overlaps, legend and attribution. A generic flowchart, swimlane, sequence diagram or EventStorming timeline is not a DMFM deliverable.
