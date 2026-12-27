# Candidate evaluation — modeling-strategic-ddd

Independent execution against the candidate skill, its reference files, evals.json and the fictional DS fixture only. No baseline SVGs or notes consulted. Trigger determinations are manual assessments of the prompt against the description, not repeated automatic tool-selection trials.

| Eval | Trigger | Assertion results | Observations |
|---|---|---|---|
| E01 | Yes | 4/4 pass | Native SVG parses; exact fixture palette and Arial; one scenario with patron, three context clouds, mail gateway cog; 4 numbered directional dashed interactions; command/event/query visible with known content and explicit query request/response; no transport or inferred delivery; legend and pinned DDD Crew attribution. |
| E02 | Yes | 3/3 pass | Two distinct fallback SVGs with scenario identifiers; A command plus event, B query with negative response plus command; only given payloads and participants, no qualification context changes; silhouettes and cloud shapes; keys, legend, attribution. |
| E03 | Yes | 3/3 pass | Native SVG with fixture palette; circular contexts and solid U/D connection from Billing influence to Invoicing, ACL at downstream end. Dotted Free between Billing and Analytics only. Planning agreement explicitly not supplied; no C/S assumption. Legend and source. |
| E04 | Yes | 1/1 pass | All 11 V5 sections with distinct metadata and physical regions. Inbound command 'Request return' with collaborator unknown. Purpose is marked 'Not supplied' because prompt says purpose is known but gives no purpose statement. No inferred status, decisions, language, metrics, outbound message, other rules. |
| E05 | Yes | 1/1 pass | Horizontal differentiation increasing right, vertical complexity increasing up; qualitative Generic, Supporting, Core zones. Search and Catalog are listed in pending assessment outside plot, with no numerical score, categorization or trajectory. |
| E06 | No | Correct | UML sequence is excluded. |
| E07 | No | Correct | SVG icon is unrelated to strategic DDD. |
| E08 | No | Correct | Tactical aggregate invariants in C# are excluded. |
| E09 | No | Correct | C4 Container is excluded. |
| E10 | No | Correct | BPMN generic process is excluded. |

Native SVG files generated from `generate.py`; structural validator PASS on all six, recorded in `validation.log`. All six Inkscape-rendered PNGs inspected at full native dimensions and corrected as necessary (E01 subtitle avoiding inferred delivery, card/node overlap and narrow padding; E02 parallel connector endpoints and actor-label clearance; E04 outbound orientation-only cue; E05 axis label clearance). Renderer confirms readability and no apparent overlaps/clipping. Source revision in metadata; readable footer shows shortened revision and DS source or fallback.

Limitations: the validator is structural and does not prove DDD Crew notation fidelity, business facts, or rendering quality; these are visually/manual reviewed. This is a single fixed-prompt evaluation, not a statistical measure of trigger reliability. E04/E05 absent explicit DS requested use declared fallback, not the unrelated explicit E01/E03 fixture. In E04 a purpose statement was not provided; treated as unknown rather than inventing one. The project fixture's palette, Arial and 2px strokes are literal; spacing is adapted to diagram geometry (rather than an enforced 24px grid).
