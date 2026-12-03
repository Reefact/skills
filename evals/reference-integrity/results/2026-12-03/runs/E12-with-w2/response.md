I checked the sources of "Big Bang Replacement" (Sylvain Aurat, Reefact, published 18 March 2026) and didn't change anything in it. Two things need fixing before I could say the sourcing holds up. The article never says where in the book the term "unknown unknowns" comes from, and I couldn't find it in the parts of the book I could open. Its only real source is an Amazon short link, with no reference entry behind it. So I can't call it fully checked yet.

## What the article cites

The article has three sections: "Retour d'expérience", "Pattern" and "Conclusion". It has no numbered citations and no References section. Its only external source is a link on the title *Domain-Driven Transformation*, which points to `https://amzn.eu/d/02gzKIxw`. The other links in the body are the series links ("Strangler Pattern" before it, "Quand les transformations ne changent rien" after it). Both work, and neither is used as evidence.

Most of the article is clearly your own experience: "Dans une mission récente, j'ai vu revenir…", "Ce que j'ai observé…". That part doesn't need a source.

## Findings

**1. "Unknown unknowns" credited to the book's authors: not verified** (section "Pattern")
The article says "ce que les auteurs du livre appellent les "unknown unknowns"", but doesn't say where in the book. I couldn't find the term in what I could open: the O'Reilly pages for both editions (description and table of contents) and the free preview of chapter 6 of the English edition. That doesn't prove the term is missing, because I only saw a small part of the book. But I can't confirm it either. Please add the chapter and page, or rephrase so the term isn't credited to the authors if you can't find it in the book.

**2. "Big Bang replacement" is in the book (supported), but the article doesn't say which ideas come from it** (section "Pattern")
- *Supported:* the term really is in the book. The English edition (O'Reilly, November 2025) has a section "Replacement—Big Bang" in chapter 6, "How to Approach the Transformation". The preview defines it the way the article does: "The new system is built from scratch on a greenfield site while the legacy system continues to operate. At some point in time, the switch is flipped from the legacy system to the new system." O'Reilly also lists a German edition from dpunkt (August 2023) whose table of contents has "5.2.1 Ersetzen – Big Bang Replacement".
- *Not verified:* the article says it summarises the book's "grandes lignes". It then lists several problems: the business keeps changing during the rebuild, urgent fixes must be made in both systems, feedback comes late, and users lose their habits. The preview I could read cut off before the risks of a big-bang replacement, so I couldn't tell which of these points are in the book and which are your own analysis. Please cite the book only for points that are actually in it, give a section or page, and keep your own analysis clearly separate.

**3. The book is cited only through an Amazon link** (formatting)
`amzn.eu/d/02gzKIxw` is a shopping redirect with no authors, publisher, year or edition. I couldn't open it, because Amazon blocked my access. So I can't tell which edition it points to, and it may stop working. Suggested fix, without changing the article's meaning:
- Add a numbered call where the book is cited, in superscript before the punctuation: `…décrit dans le livre *Domain-Driven Transformation*<sup>[1]</sup>.` Add one at the "unknown unknowns" sentence too, with a page or section.
- Add a final **Références** section, citing the edition you actually read. For the English edition, this metadata is confirmed by O'Reilly:
  `1. Carola Lilienthal et Henning Schwentner (2025). [Domain-Driven Transformation](https://www.oreilly.com/library/view/domain-driven-transformation/9798341640108/). O'Reilly Media. Chap. 6, « How to Approach the Transformation », section « Replacement—Big Bang ».`
  If you read the German edition (dpunkt, 2023), cite that edition and its section 5.2.1 instead. Don't mix the two, because the chapter numbers differ.

**4. One general claim has no source** (section "Retour d'expérience")
The article says poorly bounded microservices are a "cas malheureusement fréquent". That is a claim about the industry, not just your own experience, and nothing backs it up. Either cite a source or phrase it as something you have observed, as you do elsewhere in the article.

## Scope and limits

- **The article:** I read it on 3 December 2026 through a web-reading tool. That tool gave me the structure, links and key sentences, but not the full text word for word, so short passages may have escaped me.
- **The book:** I read only what is publicly visible on O'Reilly: the English edition's page and table of contents, the chapter 6 preview (up to the first sentence of the big-bang section), and the German edition's page and table of contents. I couldn't open the Amazon link, and I haven't read the full book.
- **Still open:** the "unknown unknowns" attribution (finding 1) and which problems come from the book (finding 2). Once you add the page or section numbers, these can be checked against the book.

Sources consulted:
- [O'Reilly, *Domain-Driven Transformation* (English, 2025)](https://www.oreilly.com/library/view/domain-driven-transformation/9798341640108)
- [O'Reilly, chapter 6 preview](https://www.oreilly.com/library/view/domain-driven-transformation/9798341640108/ch06.html)
- [O'Reilly, *Domain-Driven Transformation* (German edition, dpunkt 2023)](https://www.oreilly.com/library/view/domain-driven-transformation/9781098163426/)
- [ADMIN Magazine 78, Lilienthal & Schwentner](https://admin-magazine.com/index.php/Archive/2023/78/Revamp-your-software-architectures-with-Domain-Driven-Transformation): its visible excerpt doesn't cover big-bang replacement or "unknown unknowns".
