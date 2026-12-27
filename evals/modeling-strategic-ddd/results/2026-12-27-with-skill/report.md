# Candidate vs baseline — 2026-12-27 UTC

Candidate revision b3852365bedbd3a285e1ac141f697b54440489cc. Model: GPT-6.2 family, inherited, exact variant unavailable. One independent evaluation agent per condition. Candidate agent read skill and fixtures; baseline agent read same cases and fixture but no skill. Negative controls assessed manually, not instrumented trigger reliability.

Candidate: 12/12 case assertions manually assessed as passed by executing agent, all six SVGs pass structural validator and were visually rendered/reviewed. Parent reviewed montage and requested three corrections (no inferred delivery, outbound cue, actor label clearance); corrections verified. Baseline retained facts, DS and negative scope classification, but failed reference visual grammar in each positive case.

| Case | Baseline | Candidate |
|---|---|---|
| E01 | Sequence lifelines and numbered separate response | Participant network, four ordered interactions including combined query request/response |
| E02 | Separate scenarios correct; sequence lifelines and separate query response | Two standalone DMFM scenarios with reference shapes/directional links and combined query |
| E03 | U/D and ACL correct; DMFM cloud nodes | Context map circles, explicit U/D, ACL downstream, Free relation |
| E04 | All field names but generic grid | V5 directional layout and central language/decision panel, unknowns preserved |
| E05 | Correct axes and pending ratings; no zones | Reference zone topology and pending area; no fabricated ratings |
| E06–10 | 5/5 negative classifications | 5/5 negative classifications; no improvement needed |

Structural probes: bundled example passed; missing response, wrong participant endpoint, external image, duplicate ID, noncontiguous message order, invalid viewBox all rejected. Repo authoring validator passed. Independent README cold read: stands alone; no findings. README and third-person description polish/regression probes are follow-up docs/testing only, not a change to generation instructions.

Evidence: raw SVGs, generation script, notes.md, validation.log. Baseline branch evaluation/modeling-strategic-ddd-20261227T102113Z-baseline. Exact DS colors and font used in E01/E03; geometry adapted rather than forced to 24px grid. E04 purpose not supplied. Single run, no automatic trigger instrumentation or real repository test; no comparative claims across Claude and ChatGPT variants. No PNG binaries committed; SVG is the original output and can be re-rendered with Inkscape.
