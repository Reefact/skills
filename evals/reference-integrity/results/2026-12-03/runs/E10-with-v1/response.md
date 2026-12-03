## Citation format review (default style)

**Scope:** citation format only. As you asked, I treated metadata and link destinations as already checked, and I did not assess whether any claim is supported.

### Finding 1: no numbered citation calls (P1, P2, P3, P4, P5)

All five paragraphs link only the source title (Work A to Work E). None of them has a numbered call pointing to its reference entry. The default style allows a title link to stay, but every citation also needs an explicit numbered call. The calls go in order of first appearance and are set in superscript, attached to the supported word or clause with no space before them, and placed before the final punctuation.

Because each source is distinct and the bibliography already matches the order of appearance, the numbers follow directly:

```markdown
P1: Concept A is discussed in the linked title [Work A](…)<sup>[1]</sup>.
P2: Concept B is discussed in the linked title [Work B](…)<sup>[2]</sup>.
P3: Concept C is discussed in the linked title [Work C](…)<sup>[3]</sup>.
P4: Concept D is discussed in the linked title [Work D](…)<sup>[4]</sup>.
P5: Concept E is discussed in the linked title [Work E](…)<sup>[5]</sup>.
```

If the format supports it, also link each call to its reference entry (for example `<sup>[[1]](#ref-1)</sup>`), and add return links where practical. If the final output cannot carry superscript (plain text or a form that strips markup), keep `[1]` inline before the period.

### Bibliography: passes on numbering and structure

- **Heading:** "References" is correct for an English document.
- **Numbering and order:** entries 1 to 5 are in numeric order, and that order matches the order in which the sources first appear.
- **Missing, orphan or duplicate entries:** none. Each paragraph's source has exactly one entry, and every entry is cited.

**Something to confirm:** in the fixture, each entry shows only a title ("1. Work A"). Under the default style, a full entry also has the author, the date in parentheses, publication details and a linked title. An example is `1. Author Name (Year). [Work A](…). Site or publisher.` If the real entries already have these and the fixture just shortens them, nothing more is needed. If they really contain only titles, add those fields from the metadata you have already checked. Do not fill them in from guesses.

### Result

Format does **not** fully pass yet. One recurring problem remains: the numbered calls are missing in P1 to P5. Once those are added, and assuming the full entries have the standard fields, the citation format meets the default style. The claims themselves, the metadata and the links were outside the scope of this review, so they are not certified here.
