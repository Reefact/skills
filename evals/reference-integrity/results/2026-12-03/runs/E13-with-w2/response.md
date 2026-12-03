I checked only the citation format of *Peut-on déléguer l'ingénierie sans éroder l'expertise ?* against my default style. I did not judge the content, and I did not check whether the sources support the claims. I made no edits.

**Overall:** the bibliography is in good shape. The in-text calls don't follow the default style in four recurring ways, listed below. The format check is not fully passed.

## How I read the article

- **Date:** 2026-12-03.
- **Method:** my environment could not download the page directly (the proxy refused it). I read it through a web-fetch tool, which converts the HTML to Markdown and summarizes it.
- **What I covered:** all 12 in-text calls (with a few words around each), the four figure captions, and the full `Références` list of 13 entries.
- **Limits:**
  - I didn't see the raw HTML. Points 1 and 2 below (no superscript, space before the call) are what the converted text shows. They match an earlier reading of the same article, which also found the calls inline. Still, please confirm them in the page source.
  - I couldn't check anchor ids directly. The table-of-contents link to `#references` is the only internal anchor I saw.

## Findings: in-text calls

**1. Calls are inline, not superscript (all 12 calls).**
The default style sets each call in superscript, brackets and locator included.
- Affected: [3], [4], [5] in the Figure 1 caption, [5] and [6] together, [8], [9], [10], [11], [12], [13, p. 2] and [13, p. 3].
- Fix: `…pendant les phases automatisées<sup>[3]</sup>.`

**2. There is a space before every call (all 12 calls).**
Example: `…automatisées [3].` The style attaches the call to the word with no space.
- What's already right: every call comes before the final punctuation.

**3. Three sources have no numbered call; they are cited only through a linked title or author (refs 1, 2, 7).**
The style allows title links but requires an explicit numbered call next to them.
- Affected:
  - "Un article d'InfoQ consacré à la conférence…" (ref. 1)
  - *Ironies of Automation*, Lisanne Bainbridge (ref. 2)
  - *Programming as Theory Building*, Peter Naur (ref. 7)
- As a result, these three bibliography entries are never called in the body.
- Related case: the first mention of Shen and Tamkin ("Judy Hanwen Shen et Alex Tamkin étudient 52 participants…") is also only a title link. Number [5] first appears afterwards, in the Figure 1 caption.
- The numbering does follow order of first appearance, if those title links count as the first appearance. So no renumbering is needed.
- Fix:
  - `Un article d'InfoQ<sup>[1]</sup>…`
  - `Lisanne Bainbridge<sup>[2]</sup>`
  - `Peter Naur<sup>[7]</sup>`
  - `Judy Hanwen Shen et Alex Tamkin<sup>[5]</sup>`

**4. Calls point to external sites instead of the bibliography, and the linking is inconsistent.**
- Calls [3] to [12] link straight to the source's URL (DOI, arXiv, publisher).
- [13, p. 2] and [13, p. 3] have no link at all.
- The bibliography entries have no visible anchors and no return links.
- The style asks for calls linked to their bibliography entries where the format allows, with return links where practical.
- Fix:
  - Give each entry an anchor, for example `id="ref-3"`.
  - Point every call to it: `<sup>[[3](#ref-3)]</sup>`.
  - Optionally, add a ↩ return link on each entry.
  - The external URLs then live only in the bibliography.

## Findings: figures

**5. Figure 2 is not labelled.** (Minor.)
- Figure 1 cites its source ([5], with figure and section). That's compliant.
- Figures 3 and 4 say "schéma conceptuel de l'auteur". That's compliant.
- Figure 2 ("Le développement produit du logiciel, mais alimente également une boucle de découverte.") says neither. If it's the author's own diagram, add "(schéma conceptuel de l'auteur)" as in Figures 3 and 4.

## Findings: bibliography

The `Références` section otherwise complies:
- The heading is correct for a French text.
- There are 13 entries, numbered once, in order, with no duplicates.
- Authors are named in full as published, or as an institution.
- Dates are in parentheses, and full dates are given for web sources.
- Titles are linked, mostly to the DOI.
- Volume, issue and pages are given for journal articles.
- Chapters and pages are given for books, with French labels ("p. 4–7" is correct in French).
- Reissue notices and the French translation of Sennett are kept separate from the cited edition.
- The arXiv version and its correction date are stated, and the note in ref. 6 about the corrected figures is kept.

Two small points:

**6. Ref. 12 (Storey): the title link points to the arXiv preprint, and the venue is missing.**
- The DOI 10.1145/3807966 is listed separately, and the publication behind that DOI is not named.
- The style prefers the DOI or primary publication for the title link, with publication details.
- Fix:
  - Link the title to the DOI.
  - Add the venue as it appears on the DOI page.
  - Keep arXiv as a secondary link.
- I didn't look up the venue, so I'm not supplying it.

**7. Ref. 11 (Evans): the book title is not linked.** Only the InformIT excerpt of chapter 1 is. Linking the title to the publisher's page is optional; the current entry is clear.

## Not checked

These are outside the scope you asked for:
- whether the sources support the claims;
- the accuracy of the metadata against the sources themselves;
- whether the external links work.
