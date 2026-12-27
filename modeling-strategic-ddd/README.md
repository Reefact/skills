# Modeling strategic DDD

## Purpose

Generate editable, standalone SVG diagrams that follow DDD Crew strategic modeling techniques while adopting the design system of the repository where the skill is used. It is intended for domain discovery, software design documentation and modeling workshops. It does not impose a new project design system or change business decisions.

## Features

| Model | What it describes | Reference visual grammar |
|---|---|---|
| Domain Message Flow Modelling (DMFM) | A single concrete scenario | People, context clouds, system gears, directional dashed connectors and separate numbered typed message notes; query request and response |
| Context Map | Context relationships and model influence | Context circles/ovals, relationship markings, upstream/downstream labels and integration pattern badges |
| Bounded Context Canvas (V5) | A single context's purpose, strategy, communication, language and decisions | Reference canvas with central language and decisions panel, inbound/outbound sides and three bottom evidence/uncertainty sections |
| Core Domain Chart | Relative business differentiation and model complexity | Differentiation on X, complexity on Y, generic/supporting/core zones |

The skill reads the target project's design documentation and resolves its actual typography, colors and spacing. It preserves semantic distinctions even when the design system does not define suitable colors. If no design system exists, it uses an explicit, portable fallback. Native SVG elements and text remain editable. Missing business facts remain unknown.

See the [DMFM example](assets/domain-message-flow.svg) and [method provenance](references/sources.md).

## Prerequisites

- Install the skill folder using the agent's usual repository-skill mechanism.
- Give the agent access to the target repository and the domain information to model. A design system is helpful but optional; no network access is required.
- Python 3 for the included structural validator (no third-party packages); an SVG renderer such as Inkscape for the visual check.

## Examples of use

- "Draw the order acceptance scenario as a DDD Crew DMFM SVG using this repository's design system. Show only the provided interactions."
- "Create two separate DMFM SVGs, one for the successful path and one for the rejection path."
- "Create a Context Map SVG for Billing and Invoicing. Billing is upstream and Invoicing uses an anticorruption layer."
- "Create the Bounded Context Canvas V5 for Returns, with missing fields marked unknown."
- "Make a Core Domain Chart using these stakeholder assessments and keep unrated domains outside the plot."

The consuming repository supplies the source facts and determines the destination folder. For each requested model the agent produces the SVG, checks the content and layout, and reports what remains unknown. Review the rendered SVG before adopting the model.

Manual structural validation:

```sh
python3 path/to/modeling-strategic-ddd/scripts/validate_svg.py docs/model.svg
```

## Interactions with other skills

No other skill is required at runtime. Use reference-integrity or document review skills separately where appropriate. This skill does not replace UML, C4, BPMN, EventStorming or tactical DDD implementation guidance. It can coexist with those techniques without mixing their notations.

## Known limitations

The validator checks XML, portability and selected diagram metadata, not domain truth, actual shape geometry, connector placement, visual accessibility or complete DDD compliance; those require human or agent review. DDD Crew's methods are collaborative techniques rather than formal standards. SVG styling cannot compensate for unresolved business or team relationships.

Initial evaluation (2026-12-27, GPT-6.2 family, exact model variant not exposed) compared five positive cases (six SVGs) and five negative scope controls with a no-skill baseline. The baseline preserved facts and design-system colors but used sequence-style lifelines, split query responses into numbered messages, mixed context-map notation, flattened the V5 canvas and omitted Core Domain Chart zones. The candidate improved these reference-specific details. Both runs classified all five negative controls as out of scope; actual automatic skill triggering was not instrumented. This is one small independent comparative run, not evidence across models, repeated runs or real business repositories. Design-system testing used a fictional fixture, not a production design system. The run artifacts are retained on the dedicated evaluation branches per the repository policy.

The skill adapts methods and visual conventions; it does not redistribute the upstream diagrams. DDD Crew and contributors are credited in the generated diagrams.
