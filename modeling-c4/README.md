# C4 modeling

## Purpose

Create or review software architecture diagrams based on Simon Brown’s C4 Model. A diagram should explain one architectural scope to its audience, using accurate abstractions and evidenced relationships rather than an invented architecture. The user selects only the levels that add value.

## Features

- System context (C1), container (C2), component (C3), and code (C4) diagrams.
- Supporting system landscape, dynamic and deployment views.
- Project-specific design tokens combined with explicit types, meaningful directional relationships, and readable boundaries.
- Native, standalone editable SVG, source attribution and design-system provenance.
- Structural SVG validation and review of actual renders; explicit distinction between confirmed and proposed designs.

[Example C1 diagram](assets/context-example.svg) · [C4 view conventions](references/c4-views.md) · [SVG contract](references/svg-design-system.md) · [Source notes](references/sources.md)

## Prerequisites

Provide the relevant architecture evidence (source code, existing models, decisions, or a proposed scope). The skill discovers the consuming repository’s design system; a declared neutral fallback is available. Python 3 (standard library only) runs the structural checker. An SVG viewer or renderer is needed for visual review. The skill has no required network or external generator dependency.

From this repository root:

```sh
python3 modeling-c4/scripts/validate_svg.py modeling-c4/assets/context-example.svg
python3 evals/modeling-c4/test_validator.py
```

## Examples of use

- “Create a C4 system context and container view of our modular monolith, using the repository design system.”
- “Review this component view; identify which relations cannot be inferred from the container diagram. Do not edit.”
- “Show the dependency between these three source types in a C4 code view, without assuming absent method signatures.”
- “Specify a production deployment view for the known architecture. Do not infer the staging topology.”

## Interactions with other skills

Use strategic DDD modeling for Bounded Context Canvases, Context Maps, Core Domain Charts and Domain Message Flow Modelling. Use process-level EventStorming for business scenario narratives. A generic UML sequence diagram is not a C4 dynamic diagram unless the request explicitly asks for a C4 view of static elements interacting. This skill does not require the other skills.

## Known limitations

One manual GPT-6.2 evaluation campaign compared 13 scenarios per condition. With the skill, 32/32 assertions passed, versus 30/32 without it. The two measured improvements were method provenance and avoiding an unsupported component endpoint inferred from a parent-level relationship. A fresh independent targeted repeat reproduced both improvements (8/8 assertions across those two SVG cases). The other text scenarios and scope controls showed no measured improvement. Four generated C1–C4 SVGs passed structural validation and were visually inspected; supporting view types were tested with text specifications, not rendered SVGs. The checker cannot determine architectural truth, visual geometry, or the correctness of a proposed design. Exact native auto-triggering and Claude execution were not tested.

[Evaluation suite and evidence](../evals/modeling-c4/README.md).
