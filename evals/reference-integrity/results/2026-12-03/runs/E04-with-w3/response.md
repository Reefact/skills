Here is the draft with numbered citations, in order of first appearance, and a bibliography at the end:

```markdown
Le premier concept vient d'Alex Example<sup>[1]</sup>.

Le second vient de Jamie Example<sup>[2]</sup>.

La précision est donnée à la page 12 de *First Concept*<sup>[1, p. 12]</sup>.

## Références

1. Alex Example (2024). First Concept. Example Press.
2. Jamie Example (2025). Second Concept. Example Press.
```

**What changed (formatting only)**

- **Numbering.** [A] became [1] and [B] became [2], numbered by first appearance. P3 cites the same source as P1, so it reuses [1] and adds the page as a locator: `[1, p. 12]`.
- **Source names in the text.** In each paragraph, the call was a word in the sentence ("vient de [A]"). Removing it would have broken the sentence, so I put the source's name there and attached the call to it. In P1 and P2 I used the author's name, which also gives "vient d'Alex Example" its French elision. In P3, "à la page 12 d'Alex Example" would read as if the page belonged to a person, so I used the book's title. If you'd rather use the author's name or the title throughout, I can change it.
- **Superscript.** Calls are written as `<sup>…</sup>`, which works in Markdown or HTML. In a word processor, use its built-in superscript. If the text has to stay plain, keep `[1]` inline on the line.
- **Bibliography.** It's under a `Références` heading, one entry per source, in number order: author (year). Title. Publisher.

**Not checked**

- I used the metadata you supplied as is and didn't check it against the books. That includes the year, title, publisher and page 12.
- I didn't check whether the books support what each paragraph says. Because of that, this is a formatting pass, not a confirmation that the citations are accurate.
- No links or identifiers (ISBN, publisher page) were supplied, so the entries don't have any. Send them if you want them added. I didn't make any up.
