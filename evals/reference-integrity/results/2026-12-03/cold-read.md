# Cold read of the user README

Date: 2026-12-03. Model: `claude-opus-5-5`, a fresh sub-agent. It received only a copy of
`reference-integrity/README.md`, alone in an empty folder, plus `cold-read-document/SKILL.md`. It
had no access to the repository, the evals or this conversation, so the read is independent.

## Report as returned

Verdict: needs changes

1. [explain] Features, "Default style, overridable": "A numeric style derived from a Reefact
   article". The README does not say what "Reefact" is or which article is meant. "Known
   limitations" mentions "a single article" again without naming it. A reader deciding whether to
   install cannot tell where the default style comes from.
2. [explain] Known limitations, first bullet: "the expected numbered calls and a French
   `Références` list". Nothing earlier says that the default style produces a French heading, or
   that the test document was French.
3. [rephrase] Same sentence: "numbered calls" reads as a calque of the French *appels*. Suggested
   wording: "numbered in-text citations".
4. [rephrase] Features, "Claim inventory": "are not asked for a citation". Suggested wording:
   "do not require a citation".

## Applied

All four findings were applied, using only information already in the skill:

- The article's title and its site (reefact.net) come from `references/citation-style.md`.
- The heading rule (`References` in English, `Références` in French, otherwise the document's
  language) also comes from that file.

The README states that the E04 fixture was a French draft. No new fact was introduced.

## Second cold read (after round 2)

Date: 2026-12-03. Model: `claude-opus-5-5`, a fresh sub-agent. It received only a copy of the
updated README, alone in an empty folder, plus `cold-read-document/SKILL.md`, so the read is
independent. Verdict: needs changes, with three findings:

1. [explain] The limitation names a "call-link rule" that the features never describe.
2. [explain] "Final wording" and "after the last wording fix" point to a revision history the
   reader cannot see, and the README does not say what passing E12 means.
3. [rephrase] "It is derived from..." reads as if the document's bibliography were derived from
   the article, instead of the default style.

All three were applied:

- The features now say that calls link to their bibliography entry where the format allows. That
  rule comes from `references/citation-style.md`.
- The limitations now refer to "the published version" and state what the three E12 runs did. That
  wording comes from the E12 assertions.
- The sentence now begins "This default style is derived".

No new fact was introduced.
