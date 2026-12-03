I checked the calls and the bibliography against each other and against a numeric citation style. I could not check whether the sources support the claims: the references are fictional and there is no source text, so the two cited claims are **unverified**. The structural problems are fixable now.

## Findings

**1. Entries 2 and 4 are the same reference (duplicate)**
- Where: References 2 and 4. The calls `[4]` in paragraph 1 and `[2]` in paragraph 2.
- Problem: both entries have the same author, year, title and publisher. Paragraph 2 says "the same study", so the text treats them as one source, but it uses two numbers for it.
- Fix: keep one entry and give both calls the same number. If these really are two different works, the entries have to show the difference (subtitle, edition, chapter, DOI, or 2025a/2025b). As they stand, a reader cannot tell them apart.

**2. Numbers are not assigned in order of first appearance**
- Where: the whole bibliography (2, 4, 7) and both calls.
- Problem: the first source cited is numbered 4, and the numbers skip 1, 3, 5 and 6. In a numeric style, the first source cited is [1], the next new one is [2], and so on.
- Fix: after merging the duplicate, the Example study becomes [1] in both paragraphs.

**3. Entry 7 is never cited (orphan)**
- Where: Reference 7, Jamie Example (2024).
- Problem: no call in the text points to it.
- Fix: add a call where the text relies on it, or take it out of the reference list. If you want to keep it as background, put it under a separate "Further reading" heading.

**4. Call placement and formatting**
- Where: `significant [4].` and `found X [2].`
- Problem: there is a space before each call. The calls are also inline, not superscript.
- Fix: put the call right after the word or clause it supports, with no space, before the full stop, and in superscript: `significant<sup>[1]</sup>.` If the final format can't show superscript (plain text, or a form that strips markup), keep `[1]` inline with no space before it.

**5. Bibliographic details are missing**
- Where: every entry.
- Problem: no link or DOI, and no indication of which part of the work is meant (chapter, pages). For a specific finding like "found X", a locator such as `[1, p. 12]` helps readers find the passage.
- Fix: add a reliable link (DOI or the publisher's page) and the relevant pages or section, taken from the actual work. I have not added any, because I can't verify them and they would be invented.

**6. The cited claims can't be verified, and one is vague**
- Paragraph 1, "The result was significant [4]": **unverified**. It is also unclear which result is meant and what "significant" means (statistically significant? at what threshold? practically important?). Once the source is available, name the result and state the significance the way the source reports it.
- Paragraph 2, "The same study found X [2]": **unverified**. Check that the study reports X in that scope and with that strength (finding vs. the authors' interpretation, correlation vs. causation).

**No issue: "My own preference is pairing."** This is clearly your personal opinion, so it needs no citation.

## Suggested corrected version (structure only)

> Paragraph 1: The result was significant<sup>[1]</sup>. My own preference is pairing.
> Paragraph 2: The same study found X<sup>[1]</sup>.
>
> **References**
> 1. Alex Example (2025). *Example Study*. Example Press. [link/DOI and pages to add once verified]

(Jamie Example (2024) is either cited where it's used or moved to "Further reading".)

## Status

- **Fixed in the suggestion:** duplicate entry, numbering, orphan entry, call placement and format.
- **Still open:** whether entries 2 and 4 are really the same work, the missing links and locators, and whether the source supports both claims. I can't sign this off until the source has been checked against the text.
