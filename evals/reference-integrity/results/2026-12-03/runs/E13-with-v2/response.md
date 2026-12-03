I checked only how the citations are formatted, against my default numeric style. I did not judge the content and did not check whether the sources support the claims. I didn't edit anything.

**What I could access:** I couldn't download the page directly because my network blocked the site. I read it on 2026-12-03 through a web-fetch tool, which gives me a description of the page and short quotes rather than the raw HTML. That covered every in-text call, the "Références" section (13 entries) and the figure captions. I could not click the links to see whether they work, and any detail that only shows in the HTML is as the tool described it.

**Result: the article does not fully follow the style.** The bibliography is mostly in good shape. Most of the problems are in how the calls are written in the text.

## Formatting issues

1. **Calls are not in superscript and have a space before them (every call).** All 12 calls are plain inline text with a space before them, for example "pendant les phases automatisées [3]." The style wants a superscript call with no space before it, still placed before the final punctuation: `automatisées<sup>[3]</sup>.` This affects [3], [4], [5] (twice), [6], [8], [9], [10], [11], [12], [13, p. 2] and [13, p. 3]. The calls are already in the right place relative to the punctuation.

2. **Three bibliography entries are never cited with a number: [1], [2] and [7].** The InfoQ report [1], Bainbridge's *Ironies of Automation* [2] and Naur's *Programming as Theory Building* [7] appear in the text only as title links or names. The style allows title links but still requires a numbered call. **Fix:** add [1], [2] and [7] where these works are first mentioned. That would also make the numbering visibly follow the order of first appearance. Right now the first numbered call in the text is [3].

3. **The calls link to the outside sources, not to the bibliography, and the links are inconsistent.** Calls such as [3] and [5] link straight to the DOI or arXiv page. Calls [13, p. 2] and [13, p. 3] have no link at all. None of the calls jumps to its entry in "Références", and no entry links back to the text. **Fix:** make every call link to its entry (an anchor such as `#ref-3`) and add return links where the site allows it. The external link then belongs on the title in the bibliography.

4. **The first call to [5] is in the Figure 1 caption.** Figure 1 appears before the first [5] in the body text. Citing in a caption is what the style asks for, so this is fine. It also leaves the numbering order unchanged.

## Bibliography (heading "Références", numbered 1–13, in numeric order)

These parts match the style: each source has one entry; names are written out as published; the date is in parentheses after the author; titles are linked; journal entries give the volume and pages; locators are written in French ("p.", "chapitre", "figure"). The entries for reissues say so, for example Polanyi's 2009 notice and Sennett's 2009 notice and French translation. The corrected version of entry 5 is dated.

Smaller points:

5. **Entry 11 (Evans, *Domain-Driven Design*):** the book title is not linked. Only the InformIT excerpt of chapter 1 is linked. The style asks for a linked title where possible. Linking the publisher's page for the book, if you can find a reliable one, would be enough. The current link points to an excerpt, not the book.

6. **Entry 12 (Storey, 2026):** the title links to arXiv and the DOI 10.1145/3807966 is listed separately. The entry does not name where the work was published. The style prefers the DOI or the official publisher over a preprint server and asks for publication details. **Fix:** link the title to the DOI, add the venue the DOI resolves to (I did not verify it), and keep arXiv as a secondary link.

7. **Entry 6 (Anthropic) includes a numbered call ("La version arXiv corrigée [5]").** Pointing to another entry like this is acceptable. If the calls are converted to superscript, decide whether this cross-reference changes too, so the article stays consistent.

## Summary

- **Fails:** superscript calls with no space before them (item 1); numbered calls for [1], [2] and [7] (item 2); calls linked to their bibliography entries (item 3).
- **Passes:** call placement before punctuation, the numbering itself, page locators, how each entry is built, and the heading.
- **Not checked:** whether the links work, the raw HTML markup, and whether each entry's details are correct when compared with the source itself.
