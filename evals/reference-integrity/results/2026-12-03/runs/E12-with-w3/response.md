I checked the sources in "Big Bang Replacement" (Sylvain Aurat, Reefact, 18 March 2026) and didn't change anything. I found nothing false, but I can't clear it yet: the article rests on one book, cited only through an Amazon short link, and I could confirm only part of what it attributes to that book.

**What I checked and what I couldn't**
- I read the article on 2026-12-03 through a fetch tool that gives back extracted content and short exact quotes, not the raw page. Direct access to reefact.net was blocked. So I worked from a full list of the article's claims, links and attributions, plus exact quotes of the key sentences, but not a word-by-word reading of the whole text.
- The article has no reference list, no footnotes and no numbered citations. Its only source is a link on the book title *Domain-Driven Transformation*, pointing to `https://amzn.eu/d/02gzKIxw`.
- I couldn't open the Amazon link because Amazon blocks automated access. I checked the book through the O'Reilly catalogue instead, where only the table of contents and a preview of chapter 6 can be read. The rest is behind a paywall.

**Findings**

1. **The book citation is incomplete (formatting).** The book's authors, year, edition and publisher aren't given, and the article doesn't say which chapter it draws on. The book exists in two versions, and from the Amazon link I can't tell which one is meant:
   - German original: Carola Lilienthal and Henning Schwentner, *Domain-Driven Transformation*, dpunkt, August 2023, ISBN 9781098163426 ([O'Reilly listing](https://www.oreilly.com/library/view/domain-driven-transformation/9781098163426/)).
   - English edition: O'Reilly Media, November 2025, ISBN 9798341640108 ([O'Reilly listing](https://www.oreilly.com/library/view/domain-driven-transformation/9798341640108)).

   *Suggested fix:* name the authors, the edition and chapter 6, "How to Approach the Transformation", and link to the publisher rather than an Amazon short link.

2. **"The Big Bang replacement is described in the book": confirmed for the definition.** Chapter 6 has a section titled "Replacement—Big Bang". The free preview of the chapter describes the approach the same way the article does: the new system is built from scratch while the legacy system keeps running, and then "the switch is flipped" ([ch. 6 preview](https://www.oreilly.com/library/view/domain-driven-transformation/9798341640108/ch06.html)). The section itself is behind the paywall.

3. **"What the book's authors call the 'unknown unknowns'": not verified (material).** The term doesn't appear in the parts of the book I could read, and I found no other source showing that the authors use it. Someone with the book should check the passage and add the page or section. Also note that "unknown unknowns" is a common expression and wasn't invented by these authors. "What the authors call" is fine as long as it doesn't read as if they coined it.

4. **It's unclear which drawbacks come from the book (attribution).** The Pattern section lists five drawbacks:
   - implicit, scattered business logic
   - every change made twice (regulatory changes, critical bugs, business adjustments)
   - feedback that comes late
   - a system that is already out of date when it ships
   - users losing their grip on their work

   The text doesn't say which of these come from the book and which are the author's own view. I couldn't check any of them against the book. *Suggested fix:* either attribute them clearly with a page or section, or present them as the author's analysis.

5. **"Microservices mal délimités — cas malheureusement fréquent" is unsourced (unsupported general claim).** It's a claim about how often something happens, with no evidence given. *Suggested fix:* add a source, or say it comes from the author's experience ("in my experience…").

6. **No citation needed:** the field-experience section (the recent assignment, the Excel files and scripts, changes made twice, users lost overnight) and the conclusion are clearly the author's own experience and opinion.

7. **Links:** the links to the previous and next articles in the series work ("Strangler Pattern", 8 Feb 2020, updated 26 Nov 2023, and "Quand les transformations ne changent rien", 22 Dec 2025). The page's canonical address is `https://reefact.net/big-bang-replacement/`, but the address you have also loads the article. Separately, the site footer's RSS link is broken (`https:///feed/`). That's a site-wide problem, not something in the article.

8. **Citation style (formatting, low priority):** if your team expects numbered references, the article doesn't follow that: it has no numbered citations and no reference list. This matters only if your team requires that format.

**Overall:** points 1, 2 and 6–8 are checked. Point 3 is still unverified, and the book's support for point 4 is unchecked. Before you share it, I'd either get someone with the book to confirm the "unknown unknowns" passage, or tell your team the article's one citation is thin. Fixing the book reference (point 1) is easy and helps readers find the source.
