# Process Level EventStorming

Turn domain evidence into a scenario map and independently readable Process Level EventStorming (PLES) models. Model a meaningful successful journey first, then separate alternatives by business intent and consequences rather than individual branches in code. The resulting models are workshop drafts, not business-validated outcomes.

## When to use it

- Explore a process or review an existing PLES model with business experts.
- Refine exploratory EventStorming material without moving or deleting original stickies.
- Document business decisions, reactions, constraints, handoffs, uncertain causality and candidate Bounded Contexts.
- Export editable scenario diagrams to standalone SVG using the consuming repository's design system.

Use a different modeling method for Big Picture or Design Level EventStorming, Domain Message Flow Modelling, C4 and generic technical flowcharts.

## Examples

- “Model the successful equipment lending scenario and its significant alternatives; export SVGs using this project's design system.”
- “Review this process-level board. Identify unsupported causal arrows, but make no changes.”
- “Build a scenario map and model only the waiting-list scenario. Preserve the exploratory board.”

[Example SVG](assets/process-scenario.svg) · [Notation](references/notation-and-layout.md) · [SVG contract](references/svg-design-system.md) · [Scenario decomposition](references/scenario-granularity.md)

## Project-specific styling

The skill reads the target project's design tokens and diagram conventions; it never hardcodes a particular consuming project's identity or changes its design system. A readable local EventStorming legend takes precedence. Without a local legend the documented notation preserves semantic types, while the project's typography, spacing and surfaces provide visual consistency. Without a project design system it uses a declared fallback; with an unreadable legend it avoids guessing colors and encoded connections.

Each modeled scenario is a separate native SVG, with editable text and shapes, stable note identifiers, accessible description and a record of the design system used. The scenario map and evidence register are separate. A review-only or board-only request does not trigger SVG generation. Board writes require actual access and explicit user intent.

## Validation

No dependencies are required for text modeling. For SVG generation, use Python 3 (standard library) and an available SVG renderer for visual inspection:

```sh
python3 modeling-process-level-eventstorming/scripts/validate_svg.py modeling-process-level-eventstorming/assets/process-scenario.svg
python3 evals/modeling-process-level-eventstorming/test_validator.py
```

The structural validator checks portable XML and relationship/region metadata, not domain truth, actual visual geometry or full notation compliance. Always review the render and validate behavior with domain experts. No Miro integration or native skill triggering is guaranteed by these checks.

## Provenance

Ported from [the existing STIME skill, exact source revision](https://github.com/Reefact/stime-core-team/tree/3630bacf45130b08c64c902c37aa90b16fd59dc5/.claude/skills/modeling-process-level-eventstorming), preserving the original process modeling method and extending it with portable SVG generation. Method sources: [research notes](references/research-notes.md). The earlier [Claude evaluation report](https://github.com/Reefact/stime-core-team/blob/3630bacf45130b08c64c902c37aa90b16fd59dc5/evals/modeling-process-level-eventstorming/evaluation-report.md) concerns an earlier revision; the new evaluations are separate.
