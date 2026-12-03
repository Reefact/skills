I checked the sources in "Big Bang Replacement" (Sylvain Aurat, Reefact, 18 March 2026) and changed nothing. One attribution still needs checking before I'd call the sourcing done: the book is real and does describe the Big Bang replacement, but I couldn't confirm that its authors use the phrase "unknown unknowns".

**What the article relies on**

There is only one external source: the book *Domain-Driven Transformation*, linked inline through an Amazon short link (`https://amzn.eu/d/02gzKIxw`). There is no reference list. The links to other Reefact articles (Strangler Pattern, "Quand les transformations ne changent rien", the ADR article) are reading suggestions, not evidence, so I left them out of the check.

Most of the article is the author's own mission experience and opinion ("Dans une mission récente, j'ai vu…", the conclusion). That's clearly presented as such and doesn't need a citation.

**Findings**

1. **"Ce type d'approche a un nom : le Big Bang replacement, notamment décrit dans le livre Domain-Driven Transformation": supported.**
   The book is *Domain-Driven Transformation* by Carola Lilienthal and Henning Schwentner. Chapter 6, "How to Approach the Transformation", has a section called "Replacement—Big Bang". The chapter defines it this way: "The new system is built from scratch on a greenfield site while the legacy system continues to operate… At some point in time, the switch is flipped from the legacy system to the new system." That matches the article's "construire un nouveau système en parallèle, puis remplacer l'ancien en une seule fois". I checked this against the O'Reilly preview of the English edition ([book page](https://www.oreilly.com/library/view/domain-driven-transformation/9798341640108), [chapter 6](https://www.oreilly.com/library/view/domain-driven-transformation/9798341640108/ch06.html)). The preview stops after the first sentence of the "Replacement—Big Bang" section, so I could only check the definition, not what the book says in detail.

2. **"ce que les auteurs du livre appellent les 'unknown unknowns'": unverified.**
   This is the one attribution I'd check before sharing. The phrase isn't in the parts of the book I could see (the table of contents and the chapter 6 preview). A targeted web search found nothing either. It may well be in the book, but I couldn't confirm it. Also, "unknown unknowns" is a common expression, not a term these authors coined. Two easy fixes:
   - give the chapter or page where the authors use it, or
   - reword it so it isn't attributed to them, for example "ce qu'on appelle souvent les 'unknown unknowns'".

3. **The book link doesn't say which edition is cited.**
   The Amazon short link didn't open for me (Amazon blocks automated access), so I can't tell which edition or language it points to. There are at least two editions:
   - the German original: dpunkt, August 2023, ISBN 9781098163426 on O'Reilly ([listing](https://www.oreilly.com/library/view/domain-driven-transformation/9781098163426/));
   - the English edition: O'Reilly Media, November 2025, ISBN 9798341640108.

   The link also doesn't name the authors. A short reference would fix this, for example: *Carola Lilienthal et Henning Schwentner (2025). Domain-Driven Transformation. O'Reilly Media, chap. 6 « How to Approach the Transformation ».* Link the publisher's page rather than an Amazon short link, and mention the German original if that's the edition the author read.

4. **Unsourced generalizations (minor, optional).**
   A few sentences read as general facts rather than personal observation. The main one is "des microservices mal délimités — cas malheureusement fréquent". Others are "les problèmes que cette approche sous-estime systématiquement" and "la logique métier est souvent dispersée, implicite". For a blog post they work as the author's experience. Only "cas malheureusement fréquent" would really benefit from a source or from being softened into a personal observation.

5. **Citation format (only matters if you want a formal standard).**
   The book is cited through a title link only. There's no numbered call and no References section. That's normal for a short blog post. If your team expects formal referencing, add a call such as `[1]` after the book title and the "unknown unknowns" sentence, with a short "Références" section at the end.

**What I checked, and what's still open**

- I read the article on 2026-12-03 through a web reader that returned summaries and short verbatim excerpts, not the raw page. I'm confident about the passages quoted above. I can't rule out a minor sourced detail in a part I only saw summarized.
- I couldn't open the Amazon link or the full text of the book. I only saw O'Reilly's table of contents and the chapter 6 preview.
- I didn't do a full literature review.

So the main source is real and supports the central claim, but finding 2 is still open. Before sharing, I'd confirm or reword that "unknown unknowns" attribution and say which edition of the book is cited. Everything else is optional polish.
