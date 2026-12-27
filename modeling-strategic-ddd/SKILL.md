---
name: modeling-strategic-ddd
description: Creates or reviews native SVG strategic domain models following DDD Crew reference notation and the consuming repository's design system. Use for Domain Message Flow Modelling (DMFM), Context Maps, Bounded Context Canvases, and Core Domain Charts, including their French and US/UK spelling variants. Do not use for generic flowcharts, UML sequences, C4, BPMN, EventStorming, tactical DDD code, or unrelated SVGs.
---

# Strategic DDD modeling

Produce editable, standalone SVG files, not a Mermaid substitute, screenshots, HTML, or generic process boxes. Preserve the selected DDD Crew model's semantics and visual grammar while adapting the presentation to the target repository's design system (DS).

## Workflow

1. Inspect the consuming repository's instructions, domain glossary, existing models, documentation paths, and DS. Identify the scenario, model perspective, participants, boundaries, and source facts. Do not change unrelated models or business decisions. If requested to update an existing SVG, preserve confirmed facts and scope.
2. Select exactly the appropriate reference below. If multiple models are requested, produce separate SVGs. Read [SVG and design system rules](references/svg-design-system.md) for all outputs.
   - Concrete scenario exchanging commands, events and queries: [Domain Message Flow Modelling](references/domain-message-flow.md).
   - Influence and integration between bounded contexts: [Context Mapping](references/context-mapping.md).
   - Discover or document a single bounded context: [Bounded Context Canvas V5](references/bounded-context-canvas.md).
   - Compare strategic complexity and differentiation: [Core Domain Chart](references/core-domain-chart.md).
3. Identify gaps and mark unknowns as such. Ask only when a missing decision prevents meaningful work. Do not infer architectural contracts, transport, team agreements, classifications or domain events from names alone.
4. Compose the SVG in the repository's existing documentation location (or the requested output path). Use the language of the domain and established repository naming conventions. Use the reference visual layout, semantic shapes, visible labels and legend. Prefer native SVG text, paths, shapes and local definitions; create or adapt the example [DMFM SVG](assets/domain-message-flow.svg) when relevant. The example is illustrative, not a fixed canvas or business model.
5. Check the actual model against supplied facts and reference checklist. Run `python3 <skill-directory>/scripts/validate_svg.py <file.svg> ...` when Python is available; repair failures. This verifies structure, not factual correctness or visual quality. Render every SVG with an available SVG viewer/renderer; inspect at readable scale for overlap, clipping, connectors, typography and color contrast. If no renderer is available, state this limitation.
6. Return SVG paths, model type and scope, DS source (or declared fallback), unknowns and validation results. Include DDD Crew attribution and source revision within SVG metadata and a readable footer. Do not represent a draft or unchecked output as validated.

The DS governs typography, spacing, stroke, surface, brand and suitable semantic colors. The reference notation governs the model. Never replace a bounded-context cloud in DMFM with a generic flow-box, collapse different message kinds into one, reverse upstream/downstream meaning, or move Core Domain Chart axes to fit a brand template.

The references contain the working conventions and pinned upstream links; network access is not required to apply the skill. See [source provenance](references/sources.md).
