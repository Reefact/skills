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
- **Default style, overridable.** A numeric style. In-text citations are numbered in order of first
  appearance, set in superscript with their brackets (`<sup>[1]</sup>`) just before the final
  punctuation, and linked to their bibliography entry where the format allows. Plain text keeps
  `[1]` inline. A final bibliography follows, headed in the document's language (`References` in
  English, `Références` in French). This default style is derived from the bibliography of one
  article on the blog reefact.net, *Peut-on déléguer l'ingénierie sans éroder l'expertise ?*; the
  rules are in [`references/citation-style.md`](references/citation-style.md). A style the user or
  project states explicitly replaces it for formatting. It never relaxes what counts as evidence.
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
run on 2026-12-03 with `claude-opus-5-5` sub-agents. There are 11 short fictional fixtures and
2 live articles from reefact.net:

- **Where the skill made a difference.**
  - *Default style.* Asked to apply "your default style", agents without the skill used another
    style (usually author-date) or plain inline calls in every run (E04, E10, E11). When auditing
    a live article against that style (E13), they missed the superscript and call-link rules in
    every run. With the skill, they used numbered superscript calls and, for plain text, kept `[1]`
    inline and said why.
  - *Partial access.* On abstract-only access (E09), one baseline run in three treated "not in the
    abstract" as evidence against a claim. The skill kept it *unverified*.
  - *Live article.* On a live article (E12), every baseline run left out when and how fully the
    page was read, and all three cleared the article for sharing. With the published version of the
    skill, 3 runs out of 3 stated when and how much of the page they read, reported the missing
    bibliography and the bare Amazon link, and cleared nothing while checks remained open.
- **Where it made no measurable difference.** In seven fictional scenarios, the model without the
  skill already rejected unsupported claims, left opinions uncited and invented nothing. There
  the skill adds structure (scope, explicit verdicts), which was not scored.
- **Residual instability.** With the published version, one run in three of the quotation scenario
  (E03) opened with "the attribution is confirmed" when only the publisher's listing was. In
  verification-only tasks, the skill sometimes adds formatting advice nobody asked for.
- **Narrow test conditions.** Only two live articles were tested, and only one cited book was
  reached, through publisher previews. No paywalled full text, long document or multi-article
  corpus was tested. Edits were tested only as proposed text, never on files.
- **Triggering.** Tested with a catalogue of four skills described by name and description. The
  skill was loaded in every positive run and in none of the three negative controls. Three
  negatives is few, and only one of them is close to the skill's domain.
- **Grading.** Each assertion was graded by an independent model grader that did not know which
  response used the skill, but the graders were the same model family as the agents.
- The default style is derived from the bibliography of a single blog article; other numeric
  conventions may differ.
- No systematic literature review is attempted, and access to paywalled sources is not guaranteed.
