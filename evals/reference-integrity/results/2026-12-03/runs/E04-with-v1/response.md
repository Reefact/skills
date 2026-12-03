Here is the draft in the default style. I made only formatting changes. The citations are numbered in the order they first appear, set in superscript and placed before the final period, and the bibliography is in French.

```markdown
Le premier concept vient d'Alex Example<sup>[1]</sup>.

Le second vient de Jamie Example<sup>[2]</sup>.

La précision est donnée dans *First Concept*<sup>[1, p. 12]</sup>.

## Références

1. Alex Example (2024). *First Concept*. Example Press.
2. Jamie Example (2025). *Second Concept*. Example Press.
```

**What changed and why**

- **Numbering:** A became `[1]` and B became `[2]`, in order of first appearance. P3 cites the same work as P1, so it reuses `[1]`.
- **Bare labels in sentences:** In your draft, `[A]` and `[B]` were part of the sentence ("vient de [A]"). Replacing them with a superscript number alone would have left the sentence incomplete. So I named the source in the text (the author in P1 and P2, the title in P3) and put the citation right after it. "de Alex" becomes "d'Alex" because French requires the elision.
- **Page number:** "à la page 12 de [A]" became the locator `[1, p. 12]`. This keeps the page and avoids writing it twice.
- **Bibliography:** I followed the book template, using the metadata exactly as you gave it: author (year), title in italics, publisher.

**Still to check or decide**

- **Links:** The style asks for a reliable link (DOI or publisher page) on each entry, but none was supplied, so I didn't add any. If the works have links, add them on the titles.
- **Wording in P3:** If you'd rather keep "à la page 12" in the text, use `La précision est donnée à la page 12 de *First Concept*<sup>[1]</sup>.` That way the page isn't repeated in the citation.
- **Not checked:** I only checked the format and didn't compare the sources' content, as you asked. Every reference is cited and every citation has an entry.
