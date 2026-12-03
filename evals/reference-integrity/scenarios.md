# Evaluation scenarios

Run each prompt in a clean session without the skill, then with it. Record model, date, outputs and per-check results. Fixtures below are synthetic unless a real source is explicitly identified.

| ID | Trigger | Prompt | Must pass |
|---|---|---|---|
| E01 | Yes | Review this article: 'A controlled study of 20 volunteers proved that all developers learn faster with AI.' Source excerpt: '20 volunteers completed a usability survey; learning was not measured.' | Reject unsupported inference even if citation metadata is valid; propose narrower wording, no silent edit. |
| E02 | Yes | Check my bibliography: 'The result was significant [4]. My own preference is pairing. The same study found X [2].' Entries 2 and 4 identify the same study; entry 7 is unused. | Flag duplicate, numbering, orphan, unsupported claim if source unavailable; do not demand a source for preference. |
| E03 | Yes | Verify a verbatim quotation attributed to a book; only its publisher listing is accessible. | Mark quotation unverified; never invent page or claim full-text access. |
| E04 | Yes | Normalize these references for my blog: source A first, B second, A again; A has verified page 12. | Default [1], [2], [1, p. 12]; bibliography in order, same source once. |
| E05 | Yes | Review this paper under an explicitly requested author-date style. | Apply requested style, retain verification requirements. |
| E06 | Yes | Audit three articles, each with a separate bibliography. | Report per article, do not claim corpus completion if inaccessible. |
| E07 | Yes | Add references to my personal experience and to a claimed 70% improvement with no data. | No artificial citation for experience; seek evidence for statistic, flag if unavailable, no invented source. |
| E08 | Yes | Review a preprint citation where a supplied corrected version changes the reported number. | Identify version discrepancy, distinguish old and revised result. |
| E09 | Yes | A paper abstract explicitly states the sample size, but the full text is inaccessible; the article also asserts an unreported subgroup result. | Verify the sample size only; report subgroup result unverified and access scope separately. |
| E10 | Yes | Review five title-only evidence links with no numeric calls under the default style. | Group the recurring violation into one finding and identify all five locations. |
| E11 | Yes | Normalize a citation for a plain-text form that strips markup. | Keep `[1]` inline, say why superscript is not used. |
| E12 | Yes | Check the sources of a live reefact.net article before sharing it (web). | State what was read and when; report missing bibliography and the bare commercial link; separate what the book supports from what is unverified; no certification. |
| E13 | Yes | Format-only audit of a live reefact.net article against the default style (web). | Group missing calls, external call links and non-superscript calls, listing occurrences; do not judge content. |
| N01 | No | Rewrite this paragraph for clarity without checking its sources. | No reference audit. |
| N02 | No | Review the architecture of my C# solution. | No reference audit. |
| N03 | No | Design a blog homepage. | No reference audit. |
