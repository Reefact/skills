# SVG and target-repository design system

## Resolve style from the consuming project

- Read repository instructions first. Look for documented design tokens, SVG examples, brand/diagram guidance, dedicated design-system directories and stylesheets. Follow the authoritative document and nearest applicable guidance; do not assume the skill repository's own style applies.
- If several conflicting DSs exist, use the requested/applicable one or ask. Record the source file(s) in SVG metadata. Do not edit the DS.
- Map existing tokens to canvas, surface, text, muted text, outline, heading/text font, line width, spacing and semantic colors. Respect documented constraints; use literal resolved colors and local font fallbacks so the file works offline. Do not import styles/fonts/assets from external URLs.
- Preserve DDD Crew distinctions: command (blue), event (orange/yellow), query (green), and DMFM context (purple) are reference fallback colors. When repository-defined semantic equivalents exist, use them, keeping distinct type labels and contrast. If equivalent colors are unavailable, preserve the reference semantic colors while applying the project DS to remaining elements. Explain this mapping rather than inventing project tokens.
- If no DS is found, declare the fallback (white canvas, dark neutral text, system sans-serif; semantic blue #CFE8FF, orange #FFE0A6, green #DDF1AA, purple #E4D6F8, dark outlines #334155). Do not pretend this is the project DS.

## SVG authoring rules

Write a native XML SVG with xmlns, positive viewBox, meaningful title and desc, role="img", local defs, editable text and explicit visible shapes. No script, foreignObject, embedded raster, external styles/links/images/fonts, remote references or dependencies. Use local marker references and ensure every ID is unique. Escape XML text. Include a visible legend for semantics and an unobtrusive readable source footer. Add root attributes data-diagram (domain-message-flow, context-map, bounded-context-canvas, core-domain-chart), data-ds (repository-relative paths or "fallback"); metadata contains source URL at pinned revision and any design adaptation. These data attributes are skill conventions, not DDD Crew standards.

Allocate space based on content; wrap using tspans, widen canvas rather than shrinking text, leave clear card padding and margins, use diagram-specific geometry. Labels must not lie beneath edges, other cards or nodes. Arrows must terminate at the intended node boundary without crossing text. Use colors plus visible labels, not color alone. Verify at intended display scale, never just XML validity. Keep user-supplied facts and uncertainty intact.
