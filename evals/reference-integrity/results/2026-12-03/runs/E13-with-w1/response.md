I checked the citation format of *Peut-on déléguer l'ingénierie sans éroder l'expertise ?* (Reefact, published 29 Nov 2026, last modified 3 Dec 2026) against my default numeric style. I did not look at content, claims or whether the sources support them, and I changed nothing.

**Verdict: the format does not comply yet.** The bibliography is mostly in good shape. The problems are in the in-text calls.

One thing you should know first: my default style was derived from this same article. It normalizes the article's mix of title links and numbered calls, and the style owner added the superscript rule. So most deviations below are places where the article differs from that cleaned-up version of its own convention.

## Findings

### Formatting issues: in-text calls

1. **Three sources have no numbered call: [1], [2] and [7].** In the body they appear only as named sources or title links:
   - InfoQ / Ankit Jain: "Un article d'InfoQ consacré à la conférence How to Kill the Code Review…"
   - Bainbridge: "En 1983, dans Ironies of Automation, Lisanne Bainbridge…"
   - Naur: "En 1985, Peter Naur publie Programming as Theory Building."

   The style says to keep title links if they help, but to add an explicit numbered call as well. *Fix:* add `[1]`, `[2]` and `[7]` to these sentences, each attached to the relevant name or title. Once they are added, the numbering follows order of first appearance (1, 2, 3, …), so the list doesn't need renumbering.

2. **No call is superscript, and every call has a space before it.** This affects all 12 occurrences: [3], [4], [5] (Figure 1 caption), [5] (body), [6], [8], [9], [10], [11], [12], [13, p. 2] and [13, p. 3]. Example: `…pendant les phases automatisées [3].` The calls do come before the final punctuation, which is correct. *Fix:* `…pendant les phases automatisées<sup>[3]</sup>.` Write it the same way with locators: `<sup>[13, p. 2]</sup>`.

3. **Calls don't link to the bibliography, and the entries have no return links.**
   - [3], [4], [5], [6], [8], [9], [10], [11] and [12] link straight to the external source (a DOI, arXiv or publisher page) instead of the matching entry under "Références".
   - [13, p. 2] and [13, p. 3] have no link at all.
   - No entry links back to the text.

   The style asks for call-to-entry links where the platform supports them, and return links where practical. *Fix:* point each call at the anchor of its entry (e.g. `#ref-3`) and add a "↩" back-link to each entry. Readers will still reach the external URLs through the entries.

### Formatting issues: bibliography (minor)

4. **Entry 12 (Storey, 2026) lacks a venue and mixes two versions.** The title links to arXiv (arxiv.org/abs/2603.22106), but the entry also gives DOI 10.1145/3807966, which points to an ACM publication. The entry doesn't name that venue or say which version is cited. *Fix:* name the venue the DOI belongs to and say whether the preprint or the published version is cited. The style prefers the DOI or publisher link as the title link.
5. **Entry 11 (Evans, 2003): the book title isn't linked.** Only the chapter 1 excerpt links to InformIT. *Fix:* link the title to a publisher page, if one exists.
6. **DOIs are shown inconsistently.** Entry 12 prints a visible "DOI :" label. Entries 2, 3, 4 and 7 have a DOI only as the title link. *Fix:* pick one convention and use it everywhere.
7. **Entry 6 (Anthropic, 2026) names no site.** The web template is "Author (Date). Linked title. Site". *Fix:* add "Anthropic" (or "anthropic.com") as the site. This is cosmetic.

### What already complies

- The heading is "Références", correct for a French text, and it is the final section.
- The list has 13 entries, numbered with no duplicates. Every entry is cited or named in the text, so there are no orphans.
- Entries use full author names, dates in parentheses and original titles. Journals and books are italic, with volume(issue) and page ranges.
- Entry 5 (arXiv) gives the version (v3), the deposit date, the correction date and the cited sections and figure.
- Entries 8 and 10 separate the cited edition from the linked reissue or translation.
- The [13] locators are well formed: "p. 2" and "p. 3" use French labels. The French "p. 4–7" form in the entries is also acceptable.
- Reuse is correct: [5] and [13] keep the same number each time they appear.
- Glossary links (`reefact.net/lexique/…`) are kept separate from citations, which is right.

## Scope and limits

- **What I read:** the live page, on 2026-12-03. I went through all body citations, the Figure 1 caption and all 13 entries.
- **How I read it:** I couldn't download the raw HTML because the proxy refused it. Everything above comes from reading the page through a web-fetch tool, which returns extracted text. Points 2 and 3 (spacing, missing superscript, where links go) are based on that view, so it's worth glancing at the HTML source to confirm them.
- **Not checked:** whether the external links and DOIs resolve. Point 1 is still open, so the formatting checks don't all pass.
- **Out of scope, as you asked:** accuracy, attributions, and whether the sources back the claims.
