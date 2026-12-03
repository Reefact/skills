I checked the sources in "Big Bang Replacement" (Sylvain Aurat, Reefact, 18 March 2026) and didn't change anything in it. In short, the article rests on one external source, and that source checks out as far as I could see. A few gaps are worth knowing about before you share it.

## What the article cites

The article cites one source: the book **Domain-Driven Transformation**. It links to Amazon (`https://amzn.eu/d/02gzKIxw`) and doesn't name the authors. Its other links (the Strangler Pattern article, "Quand les transformations ne changent rien", the "Legacy et modernisation" series) point to the author's own posts. They're further reading, not evidence. The article has no statistics or figures to check.

## What I could confirm

- **The book exists and fits the topic.** It's by Carola Lilienthal and Henning Schwentner. The German edition came out from dpunkt in August 2023 ([O'Reilly listing](https://www.oreilly.com/library/view/domain-driven-transformation/9781098163426/)). The English edition came out from O'Reilly in November 2025 ([O'Reilly listing](https://www.oreilly.com/library/view/domain-driven-transformation/9798341640108)).
- **The book does describe a "big bang" replacement.** Chapter 6, "How to Approach the Transformation", has a section called "Replacement—Big Bang". Its definition matches how the article presents the pattern: the new system is built from scratch while the legacy system keeps running, and then "the switch is flipped" from the old one to the new one ([chapter 6](https://www.oreilly.com/library/view/domain-driven-transformation/9798341640108/ch06.html)).
- **"Unknown unknowns" is correctly attributed.** The book's closing chapter says a redevelopment involves "so many unknown unknowns" that the effort ends up far beyond the estimates ([chapter 15](https://www.oreilly.com/library/view/domain-driven-transformation/9798341640108/ch15.html)). That's the article's argument too.
- **The internal links work.** Both the Strangler Pattern article (which itself cites Martin Fowler's "StranglerFigApplication") and "Quand les transformations ne changent rien" load correctly.

## What I couldn't confirm

- **The other arguments.** The article says its "Pattern" section summarises the book. The other points are the moving target, applying urgent changes to both systems, late feedback, user disruption, and the extra risk of poorly bounded microservices. I couldn't match any of them to the book's text, because the full big-bang section is behind O'Reilly's paywall. The ideas are common in the legacy-modernisation literature, so they're plausible. But if someone needs to know which ones come from the book and which are the author's own, the book itself is the only way to settle it.
- **The Amazon link.** Amazon blocked my automated access, so I couldn't see which edition it points to (German or English).
- **The two quotes from a client project.** "On arrête de bricoler l'ancien système…" and "on appuie sur le bouton" come from the author's own experience, with no source given. That's fine for an opinion piece, but they're anecdotes, not something anyone can check.

## Things your team might notice

- The book is cited without its authors, edition or chapter. Readers have to follow the Amazon link to find out what it is. If you add a note when you share the article, "Lilienthal & Schwentner, *Domain-Driven Transformation*, ch. 6" makes it easy to look up.
- The article is in French, in case anyone on your team doesn't read it.
- One minor site issue that doesn't affect the content: the RSS link in the site footer is broken (`https:///feed/`).

Overall it's safe to share as an opinion piece. Its one cited source is real and relevant, and the two claims I could check are faithful to it. The rest is reasonable but not checked against the book.
