# reference-integrity

A skill that checks whether a document's claims are backed by its sources, and whether its
citations and bibliography follow the expected style. It is meant for articles, reports and talks,
whether you are drafting, reviewing before publication or auditing a set of published documents.

> The instructions the agent actually follows are in [`SKILL.md`](SKILL.md), which is the source
> of truth. This file is documentation for people.

## Purpose

A bibliography can be complete and well formatted while the text still says more than its sources
do. This skill checks the link between each claim and the evidence first, and the formatting
second. It reports what it could and could not check, and does not certify a document while
material claims remain unchecked.

## Features

- **Claim inventory.** Finds the factual, empirical and historical claims, quotations, attributed
  ideas and sourced figures that need support. Clearly stated personal experience, opinions and
  hypotheses do not require a citation.
- **Claim-to-source check.** Compares each claim with what the source actually says: scope,
  population, quantities, uncertainty, causality, and the version or edition cited. A valid DOI,
  a title or a publisher listing alone is not treated as proof that the source supports the claim.
- **Three distinct verdicts.** *Unsupported* (the source available does not back the claim, or
  says otherwise), *unverified* (the source could not be read, or not the relevant part) and
  *formatting* issues are reported separately. Being able to read only part of a source is
  reported on its own and does not decide whether a given claim is supported.
- **Citation style check.** Numbering by first appearance, reused numbers, duplicate and orphan
  entries, missing metadata, locators (`[1, p. 12]`), headings and links. A rule broken in several
  places is reported as one finding that lists every occurrence.
- **Default style, overridable.** A numeric style: numbered in-text citations such as `[1]` in
  order of first appearance, and a final bibliography whose heading follows the document's
  language (`References` in English, `Références` in French). It is derived from the bibliography
  of one article on the blog reefact.net, *Peut-on déléguer l'ingénierie sans éroder l'expertise ?*;
  the rules are in [`references/citation-style.md`](references/citation-style.md). A style the
  user or project states explicitly replaces it for formatting. It never relaxes what counts as
  evidence.
- **Corpus audits.** Findings per document, with coverage tracked and inaccessible documents named.

### What never bends

- Nothing is invented: no metadata, quotation, page number, finding or claim of having read a
  source.
- Review is **read-only** unless editing is requested. Formatting changes that are authorised are
  applied without changing meaning; changes to what a claim says are proposed for the author to
  approve.
- New sources found during the review are never presented as if the author had read them.

### The path of a review

```mermaid
flowchart TD
    D["Document and its references"] --> C["Identify claims that need support"]
    C --> M["Match each claim to its source"]
    M --> A{"Is the relevant part of the source accessible?"}
    A -->|"No"| U["Unverified: say what is missing"]
    A -->|"Yes"| S{"Does it support the precise claim?"}
    S -->|"No"| N["Unsupported: propose a correction for the author"]
    S -->|"Yes"| OK["Supported"]
    U --> F["Check citation style"]
    N --> F
    OK --> F
    F --> R["Report per document: findings, scope, open checks"]
```

## Prerequisites

- The document, and for checking evidence, access to the cited sources. Whatever cannot be read
  is reported as such, never treated as passing.
- No other skill is required.

## Examples of use

- "Review the references in my article before I publish it."
- "Do these three studies support what my talk says about them?"
- "Normalise the bibliography of this draft using your default style, without changing its meaning."
- "Audit the citations of these five blog posts and tell me which ones I can trust."

## Interactions with other skills

None required. It can sit alongside an editorial review: for instance
[`cold-read-document`](../cold-read-document/) checks whether a document stands on its own, but
explicitly does not check facts or sources, which is what this skill does.

## Known limitations

Evidence from the evals in [`evals/reference-integrity`](../evals/reference-integrity/README.md),
run on 2026-12-03 with `claude-opus-5-5` sub-agents, on short fictional fixtures only:

- **Where the skill made a difference.** Asked to apply "your default style" to a French draft
  (scenario E04), agents without the skill used an author-date style in 3 runs out of 3; with the
  skill, they used the expected numbered in-text citations and a `Références` heading, as the
  style requires for French, in 3 out of 3. On abstract-only access
  (E09), one baseline run out of three treated "not reported in the abstract" as evidence against
  the claim; the three runs with the skill kept it *unverified*.
- **Where it made no measurable difference.** In 8 of the 10 positive scenarios, the model
  without the skill already passed every check: it rejected unsupported claims, left personal
  opinions uncited and invented nothing. There the skill mostly adds structure (scope statement,
  explicit verdicts, coverage). That structure was not scored.
- **Narrow test conditions.** All sources were supplied as excerpts. No run fetched a real source
  on the web, handled a paywall, or reviewed a long document or a real corpus. Edits were tested
  only as a proposed normalised text, never on files.
- **Triggering.** Tested with a catalogue of four skills described by name and description. The
  skill was loaded in every positive run and in none of the three negative controls. Three
  negatives is few, and only one of them is close to the skill's domain.
- **Grading.** Each assertion was graded by an independent model grader that did not know which
  response used the skill, but the graders were the same model family as the agents.
- The default style is derived from the bibliography of a single blog article; other numeric
  conventions may differ.
- No systematic literature review is attempted, and access to paywalled sources is not guaranteed.
