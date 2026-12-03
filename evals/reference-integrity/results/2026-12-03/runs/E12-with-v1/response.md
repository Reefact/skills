I checked the sources in "Big Bang Replacement" (Sylvain Aurat, reefact.net, 18 March 2026) and didn't change anything in it. The short version: the one source it uses is real and backs the main points I could check. But I couldn't verify part of what the article credits to the book, and the way the source is cited is thin. Nothing here blocks sharing it with your team. A few points are worth knowing first.

## What I checked

- **The article** (https://reefact.net/architecture/big-bang-replacement/, read 2026-12-03). The site blocked a direct download, so I read it through a fetch tool. That tool gave me the links, the attributions and the key sentences word for word, but not a full copy of the text. So this review covers the article's sourced and factual statements, not every sentence.
- **Its only evidence citation**: the book *Domain-Driven Transformation*, linked inline as `https://amzn.eu/d/02gzKIxw`. There are no footnotes and no reference list. The other links on the page go to the author's own related articles (Strangler Pattern, etc.), which are navigation rather than citations.
- **The book itself**: I checked it through the O'Reilly pages, which show bibliographic details, the full table of contents and short previews of each chapter. The rest is behind a paywall.

## Findings

**1. The cited book is real and does describe "Big Bang replacement". Verified.**
*Domain-Driven Transformation* is by Carola Lilienthal and Henning Schwentner. Chapter 6, "How to Approach the Transformation", has a section called "Replacement—Big Bang". It sits next to "Replacement—Step-by-Step" and "Reshaping" ([O'Reilly, table of contents](https://www.oreilly.com/library/view/domain-driven-transformation/9798341640108)). The visible preview defines it as: "The new system is built from scratch on a greenfield site while the legacy system continues to operate. At some point in time, the switch is flipped from the legacy system to the new system." ([ch. 6](https://www.oreilly.com/library/view/domain-driven-transformation/9798341640108/ch06.html)). That matches how the article presents the pattern.

**2. "Unknown unknowns" as the authors' term. Supported, with a small location caveat.**
The book does use the phrase about redeveloping a legacy system: "we are dealing with so many unknown unknowns that the actual effort exceeds the estimates many times over" ([ch. 15, "Summarizing Domain-Driven Transformation"](https://www.oreilly.com/library/view/domain-driven-transformation/9798341640108/ch15.html), preview). I found it in the summary chapter. The Big Bang section of chapter 6 is cut off in the preview, so I couldn't confirm whether the term also appears there. The attribution is fine either way.

**3. The other four problems. Unverified as coming from the book.**
The article says it is summarising the book's main points. It credits only the first problem (unknown unknowns) to "les auteurs du livre". The next four are in the author's own voice:
- the gap between a frozen system and a living business
- duplicated work
- late feedback
- users losing what they know

None of these appear in the parts of chapter 6 I could read, which stop just after the definition. They may well be in the book, but I couldn't confirm it. If your team will read these as "what the book says", someone with access to chapter 6 should check them. Otherwise, read them as the author's own analysis.

**4. Generalisations from experience. No source needed, but they are opinions.**
Two statements are general but clearly come from the author's experience and judgement, not from data:
- "microservices mal délimités — cas malheureusement fréquent" ("poorly bounded microservices — unfortunately a common case")
- the claim that the approach "sous-estime systématiquement" certain problems ("systematically underestimates")

I'm not flagging them as unsupported. Just don't present them to your team as established findings.

**5. How the book is cited. Formatting, and the edition is unclear.**
- The only citation is a shortened Amazon link (`amzn.eu/d/…`). I couldn't open it (Amazon blocks automated access), so I can't confirm which product it points to.
- That matters because the book exists in two versions:
  - the dpunkt edition of August 2023 ([O'Reilly listing](https://www.oreilly.com/library/view/domain-driven-transformation/9781098163426/))
  - the English O'Reilly edition of November 2025, ISBN 9798341640108, 464 pages
- The article gives no authors, no publisher, no date and no chapter, so a reader can't tell which version or which passage is meant.
- The article uses the English term "unknown unknowns", which suggests the English edition, but that's a guess.

If the author wants a sturdier citation (a suggestion only, I haven't changed anything), it could look like this, with the edition confirmed by the author:
> Carola Lilienthal, Henning Schwentner (2025). *Domain-Driven Transformation*. O'Reilly Media. Chap. 6, "Replacement—Big Bang".

That would ideally use a publisher link instead of a retailer short link, and a numbered call where the book is mentioned.

## Bottom line

- **Verified:** the source exists, it names and defines the Big Bang replacement pattern, and it uses the term "unknown unknowns" as the article says.
- **Unresolved:**
  - whether the other four problems come from the book (paywalled text)
  - which edition the Amazon link points to
  - the parts of the article I couldn't read word for word

I can't fully certify the article's sources, but I found nothing inaccurate. The weak point is a citation that's too vague to trace, not a wrong one.
