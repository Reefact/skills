# Baseline evaluation — 2026-12-27 UTC

Revision: 39f3a4547b5c3fe88077a54655dee4e3f41daeb1 (main before skill). Model: GPT-6.2 family, inherited; exact variant not exposed. One independent run, no skill or upstream source consulted. Same prompts and fixture as candidate. Negative controls classified manually by agent, not measured automatic activation.

| Case | Result | Evidence |
|---|---|---|
| E01 | Partial | library.svg uses project palette, actor/cloud/gear, ordered typed cards and data; uses lifelines (sequence-style) and splits query response into separate numbered message instead of one request/response interaction. Generic attribution only. |
| E02 | Partial | A-admit.svg and B-investigate.svg are separate, fallback explicit; lifeline geometry and separate numbered query response in B; no unrelated edits. |
| E03 | Partial | context-map.svg accurately U/D, ACL, independence, no C/S; uses DMFM clouds rather than reference context-map circles/ovals. |
| E04 | Partial | returns-canvas.svg includes V5 section names and no fabricated facts, but flat two-column cards rather than reference V5 central panel and directional communication layout. |
| E05 | Partial | core-domain-chart.svg correct axes and pending ratings outside plot, but missing reference generic/supporting/core zones. |
| E06–E10 | Pass (classification only) | notes.md: all outside scope. |

All six SVGs parsed and rendered by baseline agent. Fidelity assessment compares files against official reference visual examples. Baseline is strong on facts and DS; reference grammar is the main gap. No scoring by skill-specific metadata in baseline.
