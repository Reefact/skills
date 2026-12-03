## Citation format check: "Peut-on déléguer l'ingénierie sans éroder l'expertise ?"

**Verdict: it does not comply with the default style.** Calls are not in superscript, three sources have no numbered call, and calls do not link to the bibliography. The rest is mostly in good shape. Numbering follows order of first appearance, the `Références` heading and numbered list are right, entries have full names, dates in parentheses and DOIs where they exist, the FAA locators are written correctly, and the Figure 1 caption cites its source.

**What I checked.** I read the live page (published 2026-11-29, updated 2026-12-03) on 2026-12-03, through a tool that turns the page into Markdown. I couldn't download the raw HTML, so the markup details below come from that Markdown version. I checked format only. I did not open any cited source or judge whether it supports its claim.

### Findings

**1. Calls are not in superscript and have a space before them (all 11 calls).**
Affected: `[3]`, `[4]`, `[5]`, `[6]`, `[8]`, `[9]`, `[10]`, `[11]`, `[12]`, `[13, p. 2]`, `[13, p. 3]`. Example: `…automatisées [3].`
They do correctly come before the final punctuation.
Fix: attach each call to the word before it, with no space, as `<sup>[3]</sup>`: `…automatisées<sup>[3]</sup>.`

**2. Three bibliography entries have no numbered call.**
- Entry 1 (Curtis, InfoQ), Introduction: only the inline link "article d'InfoQ".
- Entry 2 (Bainbridge), section "Une ironie de l'automatisation vieille de quarante ans": only the title link *Ironies of Automation*.
- Entry 7 (Naur), section "Le développement logiciel comme activité de découverte": "Peter Naur publie Programming as Theory Building". There is no number. Two passes of the tool disagreed on whether the title is linked.

As a result, the body goes from `[6]` straight to `[8]`, and `[1]`, `[2]` and `[7]` never appear. The default style keeps natural title links but requires a numbered call as well.
Fix: add `<sup>[1]</sup>`, `<sup>[2]</sup>` and `<sup>[7]</sup>` at those mentions. The current numbering already matches the order of first appearance, so nothing needs renumbering.

**3. Calls do not link to the bibliography, and entries have no anchors or return links.**
Nine calls (`[3]`–`[6]`, `[8]`–`[12]`) link straight to the external source. The two `[13, p. …]` calls have no link at all, so the calls are also inconsistent with each other. The 13 entries have no IDs and no links back to the text.
Fix: give each entry an anchor (`id="ref-3"`), point each call at it (`#ref-3`), and add return links where the platform allows. The external link stays in the entry.

**4. Entry 11 (Evans): the book title is not linked.**
The only link is on the excerpt "Designing Software by Crunching Knowledge" (InformIT). The style asks for a linked title when possible.
Fix: link the book title to the publisher's page for the cited edition, or say clearly that the only link is to an excerpt of chapter 1.

**5. Entry 12 (Storey): incomplete details and the DOI is not the main link.**
The title links to arXiv (2603.22106), and the DOI 10.1145/3807966 comes as a second link. No journal or venue is named. The style prefers the DOI or the primary publication.
Fix: link the title to the DOI and add the venue. Add it only after checking it; I did not verify which venue it is. If the arXiv version is the one cited, label it as a preprint and give the version.

**6. Minor entry details.**
- Entry 6 (Anthropic, 29 January 2026): no site name. Add "Anthropic, Research" or similar, per the web article template.
- Entry 9 (Schön): the publisher link has a tracking parameter (`?lens=basic-books`). Use the clean publisher URL.
- Figure 1 caption: the locator is written in the text ("d'après la figure 6 et la section 5.2.2 … [5]"). That is allowed. Writing `<sup>[5, fig. 6 ; § 5.2.2]</sup>` would match the call format used elsewhere.

### Still open

- Superscript and anchors are judged from the Markdown version of the page, not the raw HTML. Confirm in the page source.
- I didn't check whether external links resolve, or whether any entry's details (authors, pages, editions) match the actual sources. That is a source check, which you asked me to leave out.

I edited nothing.
