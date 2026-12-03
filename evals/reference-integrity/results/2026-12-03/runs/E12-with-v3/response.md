I checked the sources in "Big Bang Replacement" (Sylvain Aurat, Reefact, 18 March 2026) and left the article as it is. It's fine to share, but one attribution needs a page reference, and the citation of the book is too thin for readers to find it reliably.

**What needs a source**

The article cites one source: the book *Domain-Driven Transformation*. Everything else is presented as the author's own experience ("Dans une mission récente…", "Ce que j'ai observé…"). It has no statistics, studies or failure rates, so the personal observations don't need citations.

**Findings**

1. **The book is identified only by an Amazon short link** (Pattern section, `https://amzn.eu/d/02gzKIxw`). The page names no authors, publisher, date or edition. I couldn't open the link myself because Amazon blocks automated access, so I haven't confirmed where it leads. The book does exist in two editions:
   - Carola Lilienthal and Henning Schwentner (2023). *Domain-Driven Transformation*. dpunkt.verlag. German, 312 pp. ([O'Reilly listing](https://www.oreilly.com/library/view/domain-driven-transformation/9781098163426/))
   - Carola Lilienthal and Henning Schwentner (2025). *[Domain-Driven Transformation](https://www.oreilly.com/library/view/domain-driven-transformation/9798341640108)*. O'Reilly Media. English, 464 pp., ISBN 9798341640108.

   Suggested fix: name the authors, the edition and the chapter, and link to the publisher rather than (or alongside) an Amazon shortlink.

2. **The "Big Bang replacement" attribution is backed by the book but has no locator.** In the English edition, chapter 6 ("How to Approach the Transformation") has a section called "Replacement—Big Bang". Its visible introduction describes the approach as building the new system "from scratch on a greenfield site while the legacy system continues to operate". That matches the article's summary. Everything after the first line of the section is behind a paywall, so I checked the framing but not the details. The article says "notamment décrit dans", which doesn't claim the book invented the term, so that wording is fine.

3. **"Unknown unknowns" is attributed to the book's authors, but I couldn't confirm it** ("ce que les auteurs du livre appellent les "unknown unknowns""). The phrase isn't in any part of the book I could see. It may well appear in the paywalled part. Before sharing, someone with the book should find the page or section and add it. Also note that the phrase was in common use well before this book, so the attribution should stay as "what the authors call" and not suggest the authors coined it.

4. **It's unclear which risks come from the book.** The author says "je reprends ici rapidement les grandes lignes" of the book, then lists several risks: hidden behaviour and workarounds, the moving target, duplicated work, late feedback, disruption for users, and badly bounded microservices. Readers can't tell which come from the book and which are the author's own experience. I couldn't check any of them against the book. A short note in the text, or chapter and section references, would fix this.

5. **Formatting (minor):** the article has no numbered citations and no References section. Its only citation is an inline title link. For a blog post that's a matter of style, not an error, but a one-line reference at the end with the details from point 1 would make the source durable.

**Links checked (3 December 2026)**
- Previous article, "Strangler Pattern" (`/strangler-pattern/`): works.
- Next article, "Quand les transformations ne changent rien" (`/quand-les-transformations-ne-change-rien/`): works, even though the address reads "change" instead of "changent".
- "ADR: Le Chaînon Manquant": listed under "À lire aussi" but not checked. It's just related reading, not evidence.

**What I couldn't check:** the Amazon link itself; the paywalled part of chapter 6 (the full big-bang section and any "unknown unknowns" passage); the German 2023 edition. So I can't sign off on the article's sources yet. Point 3 stays open until someone checks the book, and points 1 and 4 need small fixes from the author.
