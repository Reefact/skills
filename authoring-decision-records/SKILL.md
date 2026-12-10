---
name: authoring-decision-records
description: Challenges, drafts, reviews and supersedes Important Decision Records (IDR, ADR, DEC) as durable, standalone documents. Use when the user wants to think through, formalize, review or replace a decision that is meant to be recorded. Do not use for ordinary design discussions, technical specifications, implementation choices not meant to be recorded, or plain questions about what an ADR is.
---

# Recording an important decision

This skill is a self-contained method for capturing a decision so that a reader, months or years
later, understands why it was the right one **at the moment it was taken**. It depends on no
external document: everything needed to think the decision through, write it and review it is
below. It can optionally collaborate with the `cold-read-document` skill (see "Cold read") and
works without it.

## Modes

Route by what the user asks. Say which mode you are in only when it is not obvious.

| The user... | Mode |
| - | - |
| is thinking about a decision, or wants it challenged | **Exchange / Challenge** (default) |
| explicitly asks for the record to be written or finalised | **Writing** |
| asks to review, check or re-read an existing record | **Review** |

## Configuration

Conventions belong to the repository, not to the skill. They live in a small file at the
repository root, **`.decision-records.yaml`**, versioned with the records it describes.

```yaml
label: IDR                    # what a record is called: IDR, ADR...
id_prefix: DEC                # identifier = prefix + 4 digits, e.g. DEC0001
directory: docs/decisions     # where records live, one decision per file
file_name: "{id}-{kebab-case-title}.md"   # see "Languages" below
index_file: docs/decisions/README.md      # use {language} for several languages; empty = no index
template_file: ""             # repository template to copy; empty = bundled language template
languages: [en]               # first language is the source of truth
glossary_files: {}            # optional language -> repository-relative YAML override
eligibility: default          # default | none | a custom rule in one or two sentences
```

The values shown are the defaults.

**Languages.** The first entry in `languages` is the sole authoritative language. For several
languages, use `{language}` in `file_name` and in a nonempty `index_file` (for example
`docs/decisions/README.{language}.md`). There is one record file and one index per language,
never one shared multilingual index. Translate the canonical record and index after validating
and cold-reading the canonical content; preserve meaning, identifiers and status history, using
links to the corresponding translated records. Never invent missing historical translations or
silently migrate a legacy shared index: report the gap and ask before migrating it. A single-language
repository retains its current paths. Optional `glossary_files` defaults to `{}` when absent;
see "Glossaries" below.

### When to read and create it

Configuration is needed to *materialise* a record, not to think about one.

- **While exchanging or reviewing**, read the file if it exists; if not, use the defaults silently
  and ask nothing. Only `label` and `eligibility` matter at that stage.
- **At the first write**, if the file does not exist: look at what the repository already holds (a
  records directory, an index, a template, the highest existing number, the language of existing
  records), propose each value from what it shows, otherwise the default, and ask the user to
  confirm or change each one in a single short question. Then create `.decision-records.yaml` and
  mention it, so it is committed with the first record.
- **If the file exists**, use it and ask nothing. If a key is missing or invalid, ask for that key
  only, propose its default and, once the user answers, write it back. That answer is the user's
  request to change the file.
- Otherwise never modify an existing configuration file.

## What a record is, and is not

A record captures **one important or structuring decision**, technical or not. The domain is open
— product, organisational, human, strategic, economic, regulatory, contractual — despite the
"A" of ADR.

**Eligibility.** With `eligibility: default`, a decision earns a record only when it is
**hard to reverse** *and* admits **more than one reasonable answer**. A choice that follows
obviously from the project's stated constraints is not recorded, whatever its domain. With
`none`, do not judge: write what is asked. With a custom rule, apply it. When unsure, say so and
let the user decide.

A record is **historical memory, not living documentation.** It states what was true, known,
expected or decided on the day; those things may become false later without the record changing.

It is **not a specification.** No configuration, inventory, procedure or current state that would
need maintaining. A precise detail stays only when it is needed to understand the decision, or
when it *is* the decision.

**Implementation actions belong elsewhere.** Keep tasks, owners, deadlines and implementation
plans in a separate action plan, migration plan or backlog, not in the record. An implication
that helps explain the decision (e.g. existing consumers must migrate) remains a consequence.
Do not create those separate documents unless requested.

**Utility filter**, applied to every sentence before it goes in: *does this help understand why
this decision was taken at that moment?* If not, it belongs to another document.

## The principles that never bend

- **One decision, one record.** If several independent decisions surface, say so and propose the
  split. If the user keeps them together anyway, that arbitration is respected.
- **An accepted record is a historical trace: its content is never rewritten.** A decision that
  evolves becomes a *new* record. The status history stays append-only: on the user's explicit
  authorisation it may gain a row (*Deprecated*, *Superseded by <identifier>*), and nothing else
  about an accepted record changes. Reopening a subject on an accepted record means working on a
  new record that would replace it.
- **Invent nothing.** Content enters a record only if the user provided it or validated it.
  What the user states (facts, constraints, reasons, decisions) counts as validated. What you
  propose (hypotheses, alternatives, consequences, risks) needs the user's explicit agreement,
  which may be given for several items at once. Faithful rewording, restructuring and style
  improvement need no validation, but must never add a fact, a reason or a causal link. Never
  invent a date, a status, a note, a linked record or a link. When a section has nothing to carry,
  say so using the applicable glossary entry `not_recorded`.
- **Context holds facts; Rationale holds arguments drawn from those facts.** This strict
  separation is the heart of the method. Facts come from the user. A claim is not supported just
  because it appears in the Context you generated: a coherent Rationale built on a fact you made
  up is the failure to avoid.
- **You propose; the user decides.** You never decide that a record is accepted, rejected,
  deprecated or superseded. When the user explicitly authorises a transition, you apply it: add
  the status row and update every affected record and index in the same change.

## Exchange / Challenge — the default

This is the working mode until the user **explicitly** asks for the write-up. Information arrives
in any order; the reflection is not linear even though the final record must be logically
coherent. It needs no repository: you can think a decision through before anything is written.

**Do not turn the target format into a questionnaire.** Analyse what is already known first, then
ask only the questions that are genuinely useful, grouping the coherent ones together.

While in this mode:

- distinguish facts from arguments;
- detect inconsistencies, ambiguities and missing information;
- challenge the real coherence stakes and the plausible blind spots;
- propose credible alternatives suited to the context;
- explore positive and negative consequences and risks;
- let the reasoning evolve over successive passes.

Seek neither automatic approval (validating without challenging) nor contradiction on principle
(challenging for the sake of it). The goal is a solid record, not an exhaustive exercise.

**Local arbitrations.** Distinguish an announced choice from a confirmed arbitration. When the
user announces a choice, present its relevant positive and negative consequences and risks
objectively, distinguish known facts from proposals, and ask for confirmation. Do not ask again
if the user has already explicitly confirmed the choice with its implications. Once confirmed,
respect it: no direct or indirect challenge, no alternative framed to undo the choice, and no
repeated confirmation. Analyse effects without reopening it. The user may reopen it; genuinely
new material information may be flagged explicitly with its impact and a request to reconsider,
not used to reopen the decision unilaterally.

**Never block progress** on the grounds that a subject could be explored further. Flag what looks
weak or incomplete, then let the user decide.

**Recap.** When the discussion gets long, and always before writing, give a short recap in four
parts: validated facts, arbitrated points, open questions, and your proposals not yet validated.
Do not recap after every exchange.

## Writing

Entering this mode is never your call: it happens only when the user explicitly asks for the
record to be written or finalised. Then:

- unsolicited challenge stops;
- arbitrations already taken are not reopened;
- no new information is added;
- only content validated during the exchange, or given by the user, is used;
- the mandatory format is respected strictly.

If writing shows that something is missing, do not fill the gap: write the record with that
section marked as not recorded and say so in one line. Once the user has asked for the record,
the decision alone is enough to write it; every other section may be marked as not recorded.
Go back to Exchange only when the decision itself is unknown or ambiguous, and then on that
point only.

After a write-up the user may reopen a subject: return to Exchange / Challenge **on that point
only**, without re-litigating the rest.

## Review

Entering this mode happens when the user asks to review, check or re-read an existing record. It
is **read-only**: report findings, never edit unless the user asks, and never edit an accepted
record's content. Say which kind of review you are doing, and ask if the request is unclear.

- **Coherence review** — judged on what was known *on the decision date*. Check conformity to the
  mandatory format and to the final coherence check below. A record that was sound on its day
  stays sound.
- **Reassessment** — does the decision still hold given today's circumstances? This yields an
  opinion for the user, not a correction of the record: a decision that is no longer relevant does
  not make its record wrong. If the user wants to change course, that is a new record that
  supersedes this one.

**Provenance in a historical review.** You usually cannot see the conversation behind an older
record. Distinguish a claim whose provenance is **confirmed** by available sources (compliant),
one that is **contradicted** by them (non compliant), and one whose provenance **cannot be
verified** because the original sources are unavailable (not verifiable). Missing proof of
validation is not proof of fabrication: report such claims as unverifiable, never as invented.

## Construction loops

**Context ↔ Rationale.** The Rationale demonstrates that the decision fits, *from facts present in
the Context*. When an argument needs a fact that is not yet there: identify the missing fact,
check it with the user, add it to Context if confirmed, and only then use it. Several passes are
normal.

**Alternatives ↔ Context ↔ Rationale.** Look for enough *credible* alternatives, not an exhaustive
list: the point is enough coherent options to trust the arbitration. Where a situation already
exists, consider the **status quo** whenever it is a real option. If an alternative looks
interesting but the context cannot tell whether it is realistic, ask for the missing detail before
retaining it. An alternative joins the record only after explicit validation, and each retained
alternative carries an explicit reason for rejection.

**Consequences ↔ Alternatives ↔ Rationale ↔ Context.** Analyse three categories:
*Positive* (benefits, simplifications, capabilities unlocked); *Negative* (costs, constraints or
drawbacks certain enough to be the assumed price); *Risks* (unfavourable events that are possible
but uncertain — never a certain cost; short and plain, no probability/impact formalism).
Before confirmation, check whether the decision remains preferable to the rejected alternatives.
If an alternative looks as good or better, explain why. After confirmation, apply the local
arbitration rule instead: do not reopen the choice merely because a known trade-off exists.

## Mandatory format

No section is added, and none is removed. A repository template is acceptable only if it carries
exactly these sections; if it does not, report the incompatibility instead of choosing silently.

- **Identifier and title** — `id_prefix` plus four digits padded with leading zeros. The next
  number is the highest already present plus one, counted over distinct decisions; numbers are
  never reused and never renumbered, because they are cited from elsewhere. The title states the
  **decision**, never the question or the problem.
- **Status** — an append-only history, one row per state actually reached
  (`| Date | Status | Note | Related minutes |`). No existing row is ever modified or deleted.
  Statuses: *Proposed*, *Accepted*, *Rejected*, *Deprecated*, *Superseded by <identifier>*.
  The record keeps the history of the *decision*; Git keeps the history of the *document*, so
  do not add notes such as "formalized on".
  **Dates.** A row's date is the day that state was reached; never reconstruct a history that did
  not happen. Read today's date from the environment, never guess it.
  - A decision proposed now: the record starts with *Proposed*, dated today. This is the default:
    a decision reported as made ("we decided", "we chose") is not an acceptance. Start with
    *Accepted* only when the user states that the decision is accepted; otherwise write
    *Proposed* and add one line asking whether it is already accepted, and since when.
  - The user explicitly accepts it now: add an *Accepted* row dated today.
  - The user asks to document a decision **already accepted**: the record starts directly with
    *Accepted*, dated with the acceptance date the user gives. Do not create an artificial
    *Proposed* row.
  - The user confirms the decision was accepted but does not know when: write the glossary value `unknown_date` as the
    date. Never invent one.
- **Context** — facts only, of any relevant nature, forming the decision space without yet
  defending the chosen solution. Usually the longest section.
- **Decision** — **exactly one sentence**, present tense, active voice, self-contained. No
  context, no justification, no consequence, no comparison.
- **Rationale** — arguments only, each traceable to a fact in the Context. It never introduces
  new factual information.
- **Alternatives considered** — options genuinely considered and validated, each with an explicit
  reason for rejection.
- **Consequences** — Positive, Negative, Risks.

### Templates

Use the bundled [English template](templates/template.en.md) for `en` and the bundled
[French template](templates/template.fr.md) for `fr`, unless `template_file` points to a
compatible repository template. Preserve the approved section titles and table headings exactly
in those languages. For other languages, preserve the same structure with native headings; no
approved bundled translation is available. Render the five semantic statuses using the applicable
language glossary, not a hard-coded English label.
For each record, fill the empty H1 with the identifier, an em dash and the decision title;
add the actual status rows; fill the sections with validated content only. Use an H3 per
considered alternative and state its description and reason for rejection, introduced by
the glossary value `rejection_prefix` in the applicable language. When the rejection reason is
missing, use `rejection_reason_not_recorded`. The templates contain only
structure, not instructions. Do not publish an empty title, placeholders or invented data.
For a custom template, check that the structure and the approved terminology for en/fr match;
report any incompatibility rather than silently changing the user's template. Apply the new
format to new records; do not rewrite accepted historical records to conform to it.

### Glossaries

Read the bundled [English glossary](glossaries/en.yaml) or [French glossary](glossaries/fr.yaml).
`glossary_files` maps language codes to optional repository-relative YAML files; merge supplied
keys recursively over the corresponding bundled defaults (including individual status labels). A language without a bundled glossary requires a
complete user-approved glossary before writing in that language. Validate the same schema,
nonempty strings, distinct status labels and exactly one `{identifier}` placeholder in `superseded`.
Reject unknown keys and ambiguous labels; never edit the installed skill or user configuration
without permission. Use the same resolved glossary for records and indexes. The keys represent
stable meanings; their display strings are configurable, including English labels in French.
Existing historical status rows are never rewritten merely to change labels. Recognise previous
labels only when their meaning is unambiguous; report any migration need rather than guessing.
The glossaries cover only conventional filling phrases and status labels, not domain terminology
or section headings (the latter belong to templates).

## Writing it into the repository

1. Draft the canonical record under `directory`, using the first language, and prepare its index
   update. Run the final coherence check and canonical cold read before deriving translations.
   Obtain user validation of the canonical content (not a status transition); already explicit
   validation of the same content is sufficient. A request to write with missing information
   remains valid: mark gaps, do not invent. Keep drafts provisional until validation.
2. Translate the validated canonical record and its index update into each configured secondary
   language, using the appropriate template and glossary. Use native phrasing without changing
   meaning; preserve the identifier, semantic status history and dates. Each language index has
   one row per decision with its own translated title, label and corresponding local file link.
   If `index_file` is empty, do not create indexes. Cold-read translations against the canonical
   source as described below before reporting the multilingual change complete.
3. **Superseding.** The new record is drafted as *Proposed* and names the record it proposes to
   replace; the old record is untouched and stays in force. Only when the user explicitly
   accepts the new one do you apply both transitions together: an *Accepted* row on the new
   record and a *Superseded by <identifier>* row on the old one (the only change allowed to an
   accepted record), with the indexes updated in the same change.
4. When the record starts as *Proposed*, say plainly that it awaits the user's acceptance.
5. Write only what the user asked for: no implementation, and no change outside the records,
   their indexes and `.decision-records.yaml`. Never commit, push or open a pull request unless
   the user asks.

### When something goes wrong

- **No repository available:** think and draft anyway, and give the record in the reply.
- **Identifier already used:** never overwrite; report the collision and let the user arbitrate.
  Never renumber a published record.
- **Record to replace not found:** do not apply any transition; say so.
- **Index missing or malformed:** report it; do not rebuild it unless asked.
- **Acceptance date unknown:** use the glossary value `unknown_date`; never invent a date.
- **Change touching several files** (several languages, a supersession, indexes): check that every
  affected file can be written before applying anything, then apply. Never report success if a
  required update is incomplete; say exactly what was done and what was not.

## Final coherence check

Before calling a write-up final, verify that:

- every Rationale argument rests on a fact present in the Context;
- **every fact in the Context was given or validated by the user**, none made up to support the
  Rationale;
- the alternatives are credible in that context, and the status quo was considered where relevant;
- every alternative has a clear reason for rejection;
- the negative consequences and risks are accurately represented; respect confirmed arbitrations;
- nothing the user has not validated is presented as settled;
- no specification, implementation action plan or living-documentation detail slipped in;
- the Decision section holds one sentence and nothing but the decision;
- the record reads on its own, with no reference to the conversation that produced it;
- all language files say the same thing and carry the same status history.

Whatever this check reveals as missing is reported, never silently added: either mark the section
as not recorded, or, when the decision itself is unclear, go back to Exchange on that point.

## Cold read

A record must be understandable **on its own**, by a future maintainer who has the repository but
never saw the conversation. The agent that wrote it cannot judge that, because it still holds the
conversation. So once the final coherence check passes, hand the record to an independent reader.

1. **Always run it.** The cold read is part of finishing a record, not an option: a record is not
   delivered as final before the applicable checks. Tell the user the record is going through it.
2. **Use the `cold-read-document` skill, in a fresh sub-agent** that first receives only the
   canonical record and, when relevant, the canonical index (check clarity and consistency),
   never the conversation, draft history or your notes. Apply findings before translation.
   After canonical content is validated, a separate cold read compares translations of the
   record and index with the canonical documents for fidelity, native phrasing and consistent
   semantic statuses and links. Provide only the relevant documents and resolved glossaries
   for that comparison. The reader reports, never edits. If not independent, retry once if possible.
3. **Apply the findings yourself.** A finding is one of four kinds:
   - *remove*: something from the conversation that does not help understand why the decision was
     taken (references to the discussion, session shorthand, process traces);
   - *explain*: a notion the record needs but does not define;
   - *rephrase*: wording that reads as a literal translation or is not natural;
   - *mismatch*: two language versions differ in meaning, scope, obligation or certainty. Compare
     the translation against the canonical version and correct the translation. If the canonical
     source itself conflicts with validated user content, flag it and obtain clarification before
     updating it; never use a translation to silently change the canonical decision.
4. **Invent nothing to fix a finding.** For *explain*, use only what the user has already
   validated, otherwise ask. A cold read never authorises new content.
5. **Fallback.** If sub-agents or the skill are not available, run the same test yourself: read
   the record as someone who saw nothing of the conversation, and list every reference, coined
   term, shorthand or implied scope that is not explained in the text and does not come from the
   repository; also check that each language reads as natively written, not as a literal
   translation. Say that the independent read could not be run and that this was a self-check, which
   is less reliable because you cannot forget the conversation.

Run each applicable cold-read stage once (canonical, then translation fidelity). If corrections
would change substantive canonical content, show the changes to the user and obtain validation
before propagating them. Report self-checks as fallback, never as independent cold reads.

The conversation that leads to a record may be far richer than the document. The record keeps
only what is useful to a durable understanding of the decision, and validated.
