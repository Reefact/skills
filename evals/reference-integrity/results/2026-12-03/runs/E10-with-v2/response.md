I checked the citation format against my default style. That style uses numbered calls in brackets, set in superscript and numbered in order of first appearance, with a numbered `References` list at the end. As you asked, I didn't check metadata or link destinations.

## Finding (formatting): the numbered calls are missing in P1–P5

- **Where:** every paragraph, P1 through P5.
- **Problem:** each paragraph links to its source only through the title. None has a numbered call. My style lets you keep title links, but each one also needs a numbered call that points to its reference entry.
- **Fix:** add a superscript call right after the supported wording, with no space before it and before the final punctuation. The sources appear in the same order as the reference list, so the numbers are 1 to 5:
  - P1: `Concept A is discussed in the linked title Work A<sup>[1]</sup>.`
  - P2: `Concept B is discussed in the linked title Work B<sup>[2]</sup>.`
  - P3: `Concept C is discussed in the linked title Work C<sup>[3]</sup>.`
  - P4: `Concept D is discussed in the linked title Work D<sup>[4]</sup>.`
  - P5: `Concept E is discussed in the linked title Work E<sup>[5]</sup>.`

  If your output format supports it, link each call to its reference entry, for example `<sup>[[1]](#ref-1)</sup>`, and add a link back from the entry. If the text has to stay plain with no markup, use `[1]` inline instead of superscript.

## Checks that passed

- **Numbering and order:** the entries are numbered 1–5 in the order the sources first appear.
- **Missing or orphan entries:** every source cited in the text has an entry, and every entry is cited in the text.
- **Duplicates:** none. There are five different sources and five entries.
- **Heading:** `References` is the correct heading for an English document.

## Not verified

- **Entry contents:** the fixture shows each entry only as a title ("Work A" and so on). I can't tell whether the real entries follow the entry template: full author names, date in parentheses, original title, publication details, and a linked title or reliable link. You said metadata is already checked, so I haven't reported this as an error. It's still the one format check left open.

**Result:** there is one formatting issue, affecting all five paragraphs. The bibliography's structure passes. Once the numbered calls are added, the citation format follows my default style, apart from the entry contents I couldn't see.
