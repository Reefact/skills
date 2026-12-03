I checked the citation format of *Peut-on déléguer l'ingénierie sans éroder l'expertise ?* against my default style. I did not judge the content, verify the claims or edit anything.

One note first: my default style was built from this article. Most of the bibliography therefore already matches it. The main exception is a rule added later by the style owner: calls must be in superscript.

## Findings

**1. Calls are inline, not superscript (all calls)**
Every numbered call is plain inline text with a space before it, for example "…pendant les phases automatisées [3]." This affects [3], [4], [5] (body and Figure 1 caption), [5], [6], [8]–[12], [13, p. 2] and [13, p. 3].
The style wants a superscript call with no space before it, placed before the final punctuation: `…automatisées<sup>[3]</sup>.` The calls already come before the final punctuation, so only the superscript and the space need fixing.

**2. Three bibliography entries have no numbered call ([1], [2], [7])**
The InfoQ report on *How to Kill the Code Review* [1], Bainbridge's *Ironies of Automation* [2] and Naur's *Programming as Theory Building* [7] appear in the text only as linked titles. They never get a bracketed number.
The style allows title links but still requires a numbered call: add [1], [2] and [7] at those passages. The numbering already follows the order in which sources first appear, so no entry needs renumbering.

**3. Calls link to external URLs, not to the bibliography, and inconsistently**
Most calls link straight to the source, for example `[3]` → `https://doi.org/10.1177/0018720814535628`. The two [13, …] calls are not links at all, and no entry has a link back to the text.
The style asks for calls that link to their bibliography entry and, where practical, for return links. Point every call, [13] included, to an anchor on its entry (for example `#ref-3`), and add a link back from each entry.

**4. Entry 11 (Evans): the book title is not linked**
"Eric Evans (2003). *Domain-Driven Design: Tackling Complexity in the Heart of Software*. Addison-Wesley." Only the chapter title ("Designing Software by Crunching Knowledge") links to InformIT. The style says to link the title where possible. Link the book title to the publisher's page and keep the chapter link as a locator.

**5. Figure 2 does not say who made it (minor)**
Figure 2 ("Le développement logiciel comme boucle de découverte") is a conceptual diagram with no source and no attribution. Figures 3 and 4 are marked "(schéma conceptuel de l'auteur)". The style asks to tell author-made conceptual figures apart from adapted ones. If Figure 2 is the author's own, add the same note. If it is adapted from something, cite the source.

## What already matches the style
- The numbering follows the order in which sources first appear. Each source keeps the same number when cited again, and page locators use the right form ([13, p. 2]).
- Figure 1, which shows data from a study, cites its source in the caption ([5], figure 6 and § 5.2.2).
- The bibliography has a final "Références" heading in French, as a numbered list from 1 to 13. Each entry appears once. Every entry gives the date in parentheses, the full author name or the organisation, the original title, publication details, and a link to the DOI or the official publisher where one exists. Entries also note chapters and pages, reissues, the French translation (10), the corrected arXiv version (5, 6) and the limits of the source (12).
- "À lire aussi" holds the site's links to related articles. It is not part of the bibliography, which is fine.

## Scope and limits
- I read the published page on 2026-12-03 through a web-fetch tool that turns the page into text. I did not inspect the raw HTML. Findings 1 and 3 come from that converted text, which shows plain bracketed links and no superscript markup. Look at the page source to confirm them.
- I did not check whether the 13 bibliography links and the DOIs still work. I also did not check entry metadata (volumes, pages, dates) against the cited works. That would go beyond a format check, but I can do it if you want.
- Findings 1–3 are clear departures from the style. Findings 4 and 5 are minor. Everything else I checked matches the style.
