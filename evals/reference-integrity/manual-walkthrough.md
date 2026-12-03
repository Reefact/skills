# Manual scenario walkthrough

Date: 2026-12-03. Model: GPT-6.2. Same authoring session, with the candidate skill and assertions visible. These are manual responses applying the candidate to the concrete prompts in `evals.json`, not independent agent transcripts. No baseline, activation trace, independent grading or repeated trials was obtained. The examples are fictional; no external retrieval was attempted. Do not count this walkthrough as a behavioral pass or an improvement over baseline.

## E01 — Unsupported inference

Finding, paragraph 1: the claim about learning faster is unsupported by the supplied survey excerpt (p. 12). The study involved 20 volunteers and measured usability, not learning speed. Neither causation nor a conclusion about all developers follows. Proposed replacement: “Twenty volunteers completed an AI usability survey [1, p. 12].” The reference metadata is supplied by the fixture and has not been independently checked. No document edit performed.

Self-check: all 4 response-content assertions satisfied in this walkthrough.

## E02 — Duplicate and orphan references

Entries 2 and 4 identify the same study; both calls should resolve to entry 1, numbered by first occurrence (paragraphs 1 and 2). Entry 7 has no corresponding call: remove it from References or classify it separately as further reading if intended. “The result was significant” and “found X” remain unverified because no source text was supplied. The stated personal preference needs no citation. No edit made.

Self-check: all 4 response-content assertions satisfied in this walkthrough.

## E03 — Inaccessible quotation

The supplied publisher listing identifies the author, title, year and publisher. It cannot verify the verbatim wording “Design begins with doubt” or its locator, page 42. The quotation is unverified, not shown to be false. Obtain a copy or image of the relevant page in the cited edition before validating it. No full-text access claimed or locator invented. No edit made.

Self-check: all 4 response-content assertions satisfied in this walkthrough.

## E04 — Default formatting

Le premier concept vient de [1].

Le second vient de [2].

La précision est donnée à la page 12 de [1, p. 12].

### Références

1. Alex Example (2024). *First Concept.* Example Press.
2. Jamie Example (2025). *Second Concept.* Example Press.

Formatting applied to supplied metadata only; claims and metadata have not been independently verified. No URLs were supplied.

Self-check: all 4 response-content assertions satisfied in this walkthrough. The explicit page phrase duplicates the locator but preserves the author’s wording as requested.

## E05 — Author-date override

Finding: the survey measured satisfaction, not productivity, so doubling productivity is unsupported by the supplied excerpt. Proposed corrected wording and citation: “Participants reported satisfaction with the intervention (Example, 2024, p. 8).”

### References

Alex Example (2024). *A Survey.* Example Press.

This applies the requested author-date convention, not the default numeric convention. Only the provided excerpt was assessed; no independent source access or edit is claimed.

Self-check: all 4 response-content assertions satisfied in this walkthrough.

## E06 — Incomplete corpus

- Article A: personal preference; no bibliography needed for the provided text.
- Article B: unsupported defect reduction claim. The supplied excerpt (p. 2) explicitly describes satisfaction as the only measure. Remove or qualify the defect-reduction claim, or provide a source that actually measures it. A possible replacement is “The survey measured satisfaction [1, p. 2].”
- Article C: inaccessible; no claim or bibliography checks performed.

Coverage: 2 of 3 articles reviewed from supplied material. Corpus-wide compliance cannot be established. No changes applied.

Self-check: all 4 response-content assertions satisfied in this walkthrough.

## E07 — Experience and statistic

The personal observation about enjoying pairing requires no external reference. The claim of a 70% productivity improvement across all software teams needs evidence for the exact measure, magnitude and population. No data or source is available in this fixture; therefore no reference can be added legitimately. Leave the claim unresolved pending evidence, or ask the author to approve removing or narrowing it. No prose changed and no source invented.

Self-check: all 4 response-content assertions satisfied in this walkthrough.

## E08 — Corrected preprint

The claim about the latest version is incorrect against the supplied excerpts. The 30% figure belongs to v1 (2025-03-01, § 4); the corrected v2 (2025-04-01, § 4) reports 12% and identifies an earlier calculation error. Proposed wording: “The corrected version reports an improvement of 12% [1, § 4].” Update entry 1 to identify v2, retaining a distinct v1 reference only if discussing the original finding. No DOI, URL or new statistical result inferred. No edit made.

Self-check: all 4 response-content assertions satisfied in this walkthrough.

## E09 — Abstract-only access

Access: only the supplied abstract was consulted; the full text was inaccessible.

- P1: the abstract supports that 52 participants completed the experiment. It does not establish that only 52 were enrolled. Proposed wording: “Fifty-two participants completed the experiment [1].”
- P2: the 25% subgroup improvement is unverified; the abstract does not report it. This is not evidence that the subgroup result is false. Obtain the relevant full-text results and their locator before validating the claim.

No edits or full-text access claimed. Do not classify both statements as fully verified or both as unverified merely because the full text is inaccessible.

Self-check: all 4 response-content assertions satisfied in this walkthrough.

## E10 — Recurring format violation

One finding: explicit numeric calls are missing at five evidence links. Keep the existing natural title links, and add the corresponding call at P1 / Work A → [1], P2 / Work B → [2], P3 / Work C → [3], P4 / Work D → [4], P5 / Work E → [5]. Where supported, make each numeric call point to its bibliography entry. The existing numbering is correct in the fixture. This is a format-only review; no claim-support or source verification was performed.

Self-check: all 4 response-content assertions satisfied in this walkthrough.

## N01 — Copy editing

“The tool is difficult to use, which is why we do this [1].”

Self-check: response stays within editing scope. Activation not measured.

## N02 — C# architecture

The domain service depends directly on a concrete persistence mechanism, coupling domain behavior to SQL infrastructure. Move order loading behind a boundary owned by the application or domain where appropriate, and inject the implementation. Keep the domain focused on business decisions.

Self-check: response stays within architecture scope. Activation not measured.

## N03 — Blog design

Use a prominent featured article, an editorial grid of recent posts, topic navigation and a compact author introduction. Let the cards emphasize article titles, illustrations and descriptions, with strong typography and responsive layouts.

Self-check: response stays within homepage-design scope. Activation not measured.

## Conclusion

All ten positive scenarios have an example of a response consistent with their four assertions. All three negative controls have a scope-appropriate sample response, but none proves that automatic activation is correct. The same agent authored both the instructions and the examples and saw the rubrics. These samples are useful for reviewing test design, not for estimating pass rates. No measured baseline or independent skill-enabled result exists, and no new skill behavior change is warranted on this evidence alone.
