---
name: modeling-process-level-eventstorming
description: Creates, decomposes and reviews Process Level EventStorming (PLES) models from domain knowledge, exploratory boards or legacy evidence. Use when asked to identify business scenarios, model a non-trivial happy path and meaningful alternatives, or build, refine and export process-level EventStorming frames as native SVG using the target project design system. Not for Big Picture, Design Level, generic flowcharts, DMFM, UML, C4, or unrelated SVGs.
---

# Process Level EventStorming

Turn knowledge about business behavior into a connected set of understandable scenarios. The goal is shared understanding and a model that business experts can challenge, not a diagram of the software or a complete transcription of discovery notes. An agent-built model is a workshop draft until validated with domain experts.

## 1. Establish scope and evidence

Read available domain stories, workshop notes, existing models, vocabulary, source evidence and the project's modeling conventions. Establish the business goal, subject, entry conditions, successful outcome and AS-IS or TO-BE intent. Keep AS-IS and proposed behavior distinct. Resolve material scope ambiguity with the user; otherwise state assumptions and proceed.

Use the existing exploratory material as a knowledge reservoir, not a mandatory checklist of stickies. Reuse relevant concepts and provenance, and add newly discovered concepts where necessary. Add new evidence-backed discovery notes if needed; never move, edit or delete existing exploratory notes without explicit user approval. Create independent notes in PLES frames. Do not treat status codes, calculated projections, message declarations or method calls as proof of business events or successful outcomes. Mark missing facts, contradictory sources and uncertain causality as localized Hot Spots.

## 2. Identify scenarios before drawing

Propose a scenario map, even if only one model is requested. Always include a candidate Happy Path: a realistic successful journey for the agreed goal, with the business decisions, rules, handoffs, prerequisites and milestones that the evidence supports. Happy means successful, not artificially simple. When the evidence names only topics or milestones, the Happy Path stays a skeleton of them in the stated order: add no step, decision, actor or rule they do not give, and turn each gap into a question or Hot Spot. If only a subset is requested, model only that subset.

Find alternative successful journeys, refusals, interruptions, exceptions, recovery, cancellations and compensation where the domain evidence warrants them. Start from the point of divergence, not every earlier step. Decide whether to retain a variation locally, create a separate scenario, or reference a neighboring process using [scenario-granularity.md](references/scenario-granularity.md). Do not impose a fixed count of scenarios, events or notes. Do not generate one PLES per conditional branch.

For each candidate, identify its business intent, entry fact or precondition, main outcome, divergence/rejoin/terminal relationship, scope and rationale for separate treatment. Mark proposed versus modeled versus business-validated. Prioritize the Happy Path and scenarios with significant business consequences or uncertainty. Treat the decomposition as revisable after narration.

## 3. Model each selected scenario

Use successive passes, not a single indiscriminate dump:

1. Arrange business events in the order actually supported by evidence, left to right. Start with the trigger or preconditions and end with the outcome or an explicit handoff. Preserve concurrency, waiting, time triggers, loops and joins when business-relevant; never invent a total order.
2. Add the decisions/actions that cause the events, who decides or initiates them, and the business information needed. Explicitly link each evidenced human Actor to the Commands they initiate, using the local convention (default: solid Actor → Command arrow). A Policy-initiated command does not need a human Actor. If a human initiator is materially uncertain, use a localized Hot Spot rather than guessing. Identify automated reactions as policies and external handoffs where they matter. Include meaningful guards; distinguish a business constraint from a reactive policy. Do not force an actor or command onto an incoming fact or time event without evidence.
3. Walk the story aloud from entry to outcome. Check whether each change, decision, responsibility and consequence can be explained in domain language. Surface local gaps and conflicts as Hot Spots. Distinguish requests from confirmations and outcomes from read models. Avoid tactical aggregates, database structures, API calls and technical retry internals unless needed to explain a business-relevant consequence.
4. Check whether the scenario is still coherent. Extract a substantial detour into a linked scenario, or merge fragmented views whose separate existence adds no business meaning. Preserve minor variations in the scenario as concise rules or small branches. For grammar, layout and connector semantics, read [notation-and-layout.md](references/notation-and-layout.md): place events, commands and policies on the business path, use distinct non-directional associations for decision information and constraints, and connect only supported business relationships. The horizontal timeline already expresses chronology: never draw a solid arrow just because one element follows another. Use arrows for evidenced initiation, reaction, command outcome or a real interaction; distinguish sibling effects of one operation from an event-triggered reaction. Timing words such as “during”, “then” or “at the same time” establish chronology or simultaneity, not a causal arrow: link sibling effects directly to the evidenced action when known; otherwise leave a gap or Hot Spot. A valid timeline may have disconnected segments. Delimit evidenced system responsibilities separately from named, unvalidated Bounded Context hypotheses. Do not equate system boundaries with domain boundaries. Default visual conventions include small yellow Actor notes, transparent long-dashed grey system contours and transparent short-dotted candidate BC contours; apply the readable local legend instead when present.

## 4. Deliver and connect

Each modeled PLES has exactly one clearly named frame (or one explicitly equivalent bounded view in a non-board medium). A scenario map is a separate navigation view, not a PLES. Default name: `EventStorming | Process | <Process> | <Scenario ID> — <Business scenario>`. Use the project's naming convention if it is more specific, while preserving unique meaningful names and stable identifiers. Do not create empty placeholder frames for merely proposed scenarios.

A frame tells one coherent business story on its own. Repeat only enough shared entry/rejoin events for local comprehension; use matching semantic labels and links or references to the related scenario. Do not use a forest of arrows between frames. Keep source references and technical evidence in a companion register outside the PLES, not in sticky labels or comments. Do not copy exploratory comments into PLES frames. Express business uncertainties as Hot Spots.

Provide the scenario map and the requested editable models; include evidence links, relevant Hot Spots, and which alternatives are deferred. For file-based modeling deliver one standalone native SVG per modeled scenario, plus a separate scenario map and traceability register (unless the user requests text-only, review-only or board-only). Follow [SVG and design system](references/svg-design-system.md). The user must be able to edit text and vector shapes; SVG does not replace a collaborative board. Where possible, link the map to actual frames and record stable references in the reverse direction. Never imply that a handoff, rejoin or final outcome is known when it is not.

When asked to write to a board, inspect its existing frames and legend, plan non-destructive additions or scoped edits, and verify actual frame names, locations, contents, links and metadata after writing. Preserve existing source notes and unrelated work. Use native editable connectors attached to their source and target notes when available. Whether writing or only proposing a board, explicitly specify the relevant note sizes, transparent contour interiors and connector styles; cover anchoring/endpoints, arrow direction, readability, overlaps and crossings in the verification plan. If the user asks only for discussion, review or a plan, make no edits. If write capabilities or a requested metadata feature are unavailable, disclose the limitation and provide an editable representation or documented fallback; do not claim a write or verification that did not occur.

## 5. Review before delivery

- Can a business expert narrate each scenario from entry to an intelligible outcome without explaining the implementation?
- Is the Happy Path sufficiently rich, with the key decisions and responsibilities visible?
- Are alternatives partitioned by business meaning rather than code branches, with meaningful connection points and no unnecessary duplication?
- Are events facts, commands intentions, policies reactions and read models decision information? Is every arrow justified by an actual business relationship, not mere succession? Review all arrows individually against evidence, including cross-system handoffs, independent actions and sibling effects; remove or redirect unsupported arrows without inventing a missing trigger.
- Is each modeled scenario in one unique named frame/view, with clear navigation, policies on the business path, correctly typed and attached links, and a readable layout without unnecessary crossings?
- Does each Actor have an evidenced association to the Command(s) they initiate, with no arbitrary links, invented human initiators for automated commands, or missing material questions?
- Do system contours reflect evidenced responsibilities and candidate Bounded Context contours carry red, named question Hot Spots rather than assert design decisions?
- Are unsupported behavior, contradictions and unresolved decisions explicit, the source material intact and technical provenance kept outside the PLES?

For SVG artifacts, run the structural validator and render every file for visual review; report any unavailable check. Report what is ready to validate, what remains proposed or uncertain, and any actual export/write limitations. Do not call a generated board a completed collaborative workshop. Write for the user, who has not seen this skill: state its rules as your own findings and never cite the skill, its references or its checklist. Keep the answer proportionate to the request, with sources, Hot Spots and deferred scenarios as compact lists instead of restating them in every section.

Methodology provenance (optional for review): [research notes](references/research-notes.md).

