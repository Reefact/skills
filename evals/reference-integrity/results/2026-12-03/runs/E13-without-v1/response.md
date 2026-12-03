I don't have a default citation style of my own, so I couldn't check the article against one. Instead, I checked it against the system it sets up for itself: numbered markers in the text, each pointing to a numbered author-year bibliography. Where a common style (APA 7 or IEEE) would settle a question, I say so. I only commented on format and didn't edit anything.

One limit: my fetch tool gave me excerpts and summaries of the page, not its raw HTML. Two reads disagreed on whether book titles are in italics. Italics and punctuation should be checked against the source before you act on those points.

## In-text citations

1. **Not every source gets a marker.** Markers [3], [4], [5], [6] and [8]–[13] appear in the text. Sources [1] (InfoQ), [2] (Bainbridge) and [7] (Naur) are only cited by a link on the title or phrase. A reader can't find them in the bibliography the same way as the others. Pick one method: markers everywhere, or a marker added next to each link.
2. **Two ways of pointing to a source.** Many markers are themselves links to the source, and some body phrases also link directly to the external URL. So the same source can be reached two ways. Normally the marker points to the bibliography and the bibliography points to the source.
3. **Page numbers are given only once.** Only the FAA source has them ([13, p. 2], [13, p. 3]). The caption of Figure 1 points to a part of [5] in plain words ("d'après la figure 6 et la section 5.2.2") instead of the same form, e.g. [5, fig. 6]. Use the locator form wherever you point to a specific part.
4. **Prose attribution plus marker.** Sentences like "En 2014, Casner et ses collègues… [3]" give author and year in the text and also a number. That isn't wrong, but it mixes author-year and numbered styles. That's fine if it's a deliberate choice; just apply it to every source.

## Bibliography

5. **Mixed style.** The list is numbered (IEEE/Vancouver style), but each entry is author-year with the year in parentheses after the names (APA style). This mix is workable, but it doesn't follow any one standard style. If you want strict APA: surnames and initials, an unnumbered alphabetical list, and "&" instead of "et". If you want strict IEEE: initials first, the year near the end, and article titles in quotation marks.
6. **Full dates are formatted inconsistently.** Entries 1, 6 and 13 write "(26 novembre 2026)", with the day first, while the others give only the year. APA would write "(2026, 26 novembre)". Either way, choose one form.
7. **Book titles vs article titles.** Article titles are plain link text with the journal in italics. Book titles (8–11) seem to be in italics (not confirmed, see the limit above). Make sure every book title is in italics, including the linked ones.
8. **Some entries lack a venue or identifier:**
   - [12] Storey: there's an arXiv link and a DOI (10.1145/3807966) but no journal or conference name. That DOI implies an ACM publication that should be named.
   - [5] Shen & Tamkin: "Prépublication arXiv:2601.20245v3" is fine, but the version is given both in the identifier and in the URL. Keep it consistent with [12], which has no version.
   - [6] Anthropic: no site or publisher name separate from the author. That's acceptable when they're the same, but name it if you follow APA (that's where the site name would go).
9. **Notes inside entries.** Some entries contain commentary ("Chapitre 1…", "En particulier le chapitre 1…") inside the reference itself. Put these after the reference in a clearly separate note, or move the chapter details into a proper chapter reference. [11] Evans already links chapter 1 that way.
10. **Translation detail in [10] Sennett.** The French edition is given in its own format ("trad. Pierre-Emmanuel Dauzat, Albin Michel, 2010 (impr. 2009)"), which doesn't follow the main entry's pattern. It also gives three different years: 2010, the 2009 printing, and a link to a 2022 reissue. Either make it a separate, fully formatted entry or cut it down to "Trad. fr. : *Ce que sait la main*, Albin Michel, 2010."
11. **Extra links are formatted differently.** Some entries add a second link ("Texte intégral (PDF)", "Résumé PubMed", "Réimpression (PDF)", "Programme officiel QCon"), and [12] puts its DOI after "DOI :". Use the same label style everywhere, e.g. always "DOI : …" for DOIs and always "Texte disponible : …" for other copies. Also, entries 2, 3, 4 and 7 have DOIs but present them only as the title link, not as a visible DOI.
12. **Author names differ between text and list.** "Donald Schön" in the text, "Donald A. Schön" in the bibliography. That's minor, but strict styles keep the names the same.

## Summary

The bibliography is mostly complete and consistent within itself. The main problems are three sources that have no marker in the text ([1], [2], [7]), the mix of numbered and author-year styles, and entries [10] and [12]. Everything else is a choice to make once and apply everywhere.
