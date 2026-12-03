I checked only the citation format. I did not judge the content and I edited nothing.

**Baseline.** The article already uses a numbered style: bracketed numbers in the text and a numbered "Références" list. That is close to IEEE, so I held it to IEEE-style conventions: every listed source has a marker in the text, sources are numbered in the order they are first cited, markers are formatted the same way everywhere, and every entry in the list follows the same pattern.

**Caveat on method.** I read the page through a fetch tool that turns it into text, so I couldn't see the HTML directly. Italics and links are reported as that tool rendered them. Treat findings 4 and 5 as worth a quick visual check.

## What needs fixing

1. **References [1], [2] and [7] are never cited by number.** The InfoQ article (ref. 1), Bainbridge (ref. 2) and Naur (ref. 7) are only named in the text or linked from it ("Un article d'InfoQ…", "En 1983, dans *Ironies of Automation*…", "En 1985, Peter Naur publie…"). There are no bracketed markers for them. As a result, the first marker a reader sees is [3]. The list is numbered by order of first mention, so adding [1], [2] and [7] where those sources come up would make it consistent.

2. **The [13] markers are not linked, but the others are.** Markers [3]–[12] link to their sources. "[13, p. 2]" and "[13, p. 3]" are plain text. Note also that "[13, p. 2]" is the only form with a page number in the text. That form is valid, but no other source gets it. Refs 8–11 list page numbers only in the bibliography.

3. **DOIs are formatted in two ways.** Refs 2, 3, 4 and 7 put the DOI only as a link target on the title (https://doi.org/…). Ref. 12 writes it out in full ("DOI : 10.1145/3807966") and links the title to arXiv instead. Choose one form.

4. **Chapter titles are styled inconsistently.** Refs 8, 9 and 10 put chapter titles in italics (*Tacit Knowing*, *Design as a Reflective Conversation…*, *The Troubled Craftsman*), the same style as book titles. Ref. 11 italicises chapter 3 (*Binding Model and Implementation*) but sets chapter 1 in roman as a link ("Designing Software by Crunching Knowledge"). Ref. 11 is also the only book entry whose book title has no link. Most styles put chapter titles in quotation marks and book titles in italics.

5. **Article titles have no marking.** Journal articles, preprints and web pages (refs 1–7, 12, 13) show their titles as plain linked text, with no quotation marks. Journal names and book titles are in italics. This is applied consistently, so the issue is minor. IEEE and most French styles still put article titles in quotation marks.

6. **Ref. 12 has no publication venue.** It gives an ACM DOI (10.1145/…) but doesn't name the journal or proceedings, and it has no volume or pages. Journal entries 2, 3, 4 and 7 have all of these.

7. **The cited edition is unclear in refs 8 and 10.** Ref. 8 cites Doubleday 1966 with page numbers but links to the 2009 University of Chicago Press reissue. Ref. 10 cites 2008 but says "Notice de la réédition de 2009". Its translation is dated "2010 (impr. 2009)" and links to a 2022 reissue. In both cases the reader can't tell which edition the page numbers refer to. State the edition the pages come from.

8. **Some entries mix references with commentary.** Refs 5, 6, 12 and 13 end with notes ("Modèle conceptuel, pas mesure longitudinale", "Document de recommandations de sécurité", and the figures and version history in ref. 6). Ref. 6 also contains a "[5]" that is a link to arXiv, not to entry 5 in the list. That is easy to misread as a citation marker. If you want to keep these notes, set them apart in a consistent way, for example as a final sentence or in brackets.

## Minor points

9. **Date formats vary.** Most entries give only a year. Refs 1, 6 and 13 give a full date ("26 novembre 2026", "29 janvier 2026", "4 mai 2017"). For web pages and press items that is acceptable, but the convention should be the same throughout.
10. **Online sources have no access dates.** IEEE asks for "Consulté le …" on web pages (refs 1 and 6, and the InformIT extract in ref. 11). Many blogs leave it out. It's optional, but worth deciding on.
11. **Figure 2 has no source line.** Figure 1 cites [5] in its caption, and Figures 3 and 4 say "schéma conceptuel de l'auteur". Figure 2 says nothing. Add a source, or the same "author's own" note.

## Already consistent

- Author names (full first names, "et" before the last author), years in parentheses after the authors, and volume(issue), pages for journal articles (refs 2, 3, 4, 7).
- Body markers that do appear are in ascending order, and grouped citations use "[5], [6]".
- Page ranges use an en dash ("p. 4–7", "775–779").
