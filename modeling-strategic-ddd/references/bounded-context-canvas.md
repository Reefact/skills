# Bounded Context Canvas (V5)

Reference: DDD Crew [Bounded Context Canvas V5](https://github.com/ddd-crew/bounded-context-canvas/tree/4fa482d6521d9f4e4a0e26a639d52d01754cb07a), resources/bounded-context-canvas-v5.jpg (V5 layout).

Use a landscape single-context canvas. Preserve reference layout (not a feature list or generic grid):
- Full-width name/header, V5 attribution on right.
- Top row, left to right: **Purpose** (business benefits and how delivered); **Strategic Classification** (domain core/supporting/generic/other; business model effect revenue/engagement/compliance/cost reduction; evolution genesis/custom-built/product/commodity); **Domain Roles** (draft, execution, analysis, gateway, other as supported).
- Large middle row: **Inbound Communication** at left (collaborator then message, arrow points toward center); **Ubiquitous Language** above **Business Decisions** within central bounded-context panel; **Outbound Communication** at right (message then collaborator, arrow points away from center). Use typed message notes and labels; make collaborator, messages and established relationships explicit. Business decisions are business rules/policies, not arbitrary implementation design.
- Bottom row, left to right: **Assumptions**, **Verification Metrics**, **Open Questions**. Make uncertainty explicit and actionable.
Do not collapse/move these fields just to accommodate DS. Enlarge canvas to fit. Record missing input as Unknown or Not supplied; do not fabricate domain type, role, purpose, terms, rules, metrics, or collaborators. Distinguish known information from hypothesis. Use semantic types for messages and a legend or explicit type labels.

Set data-role="section" and data-section keys name, purpose, strategic-classification, domain-roles, inbound-communication, ubiquitous-language, business-decisions, outbound-communication, assumptions, verification-metrics, open-questions on distinct visible regions. Review section completeness, layout/direction, language, unknowns and source attribution.
