I checked only the citation format of "Peut-on déléguer l'ingénierie sans éroder l'expertise ?" against my default style: numbered calls in order of first appearance, set in superscript with no space before them, and a final numbered "Références" list. I didn't judge the content and didn't verify the cited works. Nothing was edited.

**What I could read:** the site blocks direct downloads from my environment. So I read the page through a fetch tool that turns it into text (2026-12-03). That covered the body, all four figure captions and all 13 references. I couldn't see the raw HTML, so the superscript finding relies on that text and on the style's own notes about this article, which also say the calls are inline.

## Formatting issues

**1. The calls aren't in superscript and have a space before them (all 12 calls).**
- Every numbered call is plain inline text after a space, for example `…pendant les phases automatisées [3].` The style wants `…automatisées<sup>[3]</sup>.`
- The calls affected are [3], [4], [5] (in the Figure 1 caption and the body), [5] and [6] together, [8], [9], [10], [11], [12], [13, p. 2] and [13, p. 3].
- The calls are correctly placed before the final punctuation.
- **Fix:** remove the space and wrap each call, locator included, in `<sup>`.

**2. Three sources have no numbered call: [1], [2] and [7].**
- InfoQ/Curtis [1] is mentioned only through a title link ("Un article d'InfoQ consacré à la conférence").
- Bainbridge [2] is mentioned only as the linked title *Ironies of Automation*.
- Naur [7] is mentioned only as the linked title *Programming as Theory Building*.
- That makes them orphan entries as far as the calls go. The style lets you keep title links but still requires a numbered call.
- The numbering would stay correct once the calls are added, because these sources do first appear in positions 1, 2 and 7.
- **Fix:** add `<sup>[1]</sup>`, `<sup>[2]</sup>` and `<sup>[7]</sup>` where each source first supports a point.
- Shen and Tamkin's title link (*How AI Impacts Skill Formation*) has no call next to it either. That's acceptable, because [5] is called elsewhere, but a call at that spot would be more consistent.

**3. Calls don't link to the reference list, and the list has no return links.**
- Calls [3] to [12] link straight to outside sites (DOI, arXiv, publishers).
- [13, p. 2] and [13, p. 3] aren't links at all, which is inconsistent with the other calls.
- No reference entry has an anchor (`id`), and none links back to the text.
- **Fix:** point each call at `#ref-n`, give each entry an `id`, and add a return link where practical.

**4. Figure 2 has no attribution.**
- Figure 1 cites [5] (fig. 6 and § 5.2.2). Figures 3 and 4 are marked "(schéma conceptuel de l'auteur)".
- Figure 2 ("Le développement produit du logiciel, mais alimente également une boucle de découverte.") says neither.
- **Fix:** add "(schéma conceptuel de l'auteur)" or a source.

**5. Storey [12] is missing metadata.**
- The entry gives an arXiv link with no version (`arxiv.org/abs/2603.22106`) and a DOI (10.1145/3807966). It names no journal or venue.
- The style's preprint template expects a version, and every publication needs its publication details. With both the preprint and a DOI listed, it also isn't clear which one is being cited.
- **Fix:** name the venue that goes with the DOI and say which version you cite. If you cite the preprint, add the arXiv version (v1, v2…). If you cite the published version, link the title to the DOI. I haven't checked the venue, and I'm not supplying it.

**6. Minor points**
- **Evans [11]:** the book title isn't linked. Only the chapter 1 excerpt (InformIT) is. The style asks for a linked title where possible, for example the publisher's page.
- **Sennett [10] and Evans [11]:** the entries list several passages (Sennett: pp. 24–27, 38–39, 44; Evans: chapters 1 and 3). Each has only one call, with no locator. Adding one, such as `[10, pp. 24–27]` or `[11, chap. 1]`, would show which passage supports the sentence. The FAA citations already do this with `[13, p. 2]`.
- **Figure 1:** the source location is written out in words before the call. `[5, fig. 6]` would also work and would be more consistent with the FAA calls.

## Compliant points
- The "Références" heading is correct for a French document, and the 13 entries are listed once, in order.
- No number is used for two different sources, and there are no duplicate entries.
- The numbering matches the order in which sources first appear.
- Authors are given in full as published, with institutional authors (Anthropic, FAA) where relevant.
- Dates are in parentheses, and the original titles are kept.
- Journal articles give volume(issue) and pages, with a DOI.
- The cited edition is kept separate from the reprint the link points to. Polanyi cites the 1966 edition and labels the link as the 2009 reprint. Sennett notes the French translation.
- The preprint version and its correction date are given for [5].
- Page locators in calls are formatted correctly: `[13, p. 2]`.
- Further reading ("À lire aussi") is kept separate from the references.

## What I couldn't check
- I couldn't confirm in the raw HTML that there are no `<sup>` tags.
- I didn't test whether the links work.
- I didn't verify any bibliographic data against the cited works themselves. That includes Storey's venue and the dates of the editions.

Result: the reference list is mostly compliant. The in-text calls are not. Issues 1–3 need fixing, and 4–6 are smaller fixes.
