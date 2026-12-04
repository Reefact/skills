# Framing: documenting-dotnet-code

Status: draft, agreed with the skill's owner in discussion on 2026-12-04, revised the same day
after the baseline runs and a review of prior art ([`sources.md`](sources.md)).
This is step 1 of `authoring-skills` ("Frame"); the evals come next, the skill after them.
The skill name is `documenting-dotnet-code` (gerund form, scoped to .NET).

## Problem

Documentation comments written by an AI vary from run to run in structure, level of detail and
wording, and they often state as a promise what the code only happens to do, or a behaviour
nobody intended. The skill makes the result predictable: the same member, with the same
sources, gets the same comment, and that comment holds the member's contract and nothing else.

## Target

- **.NET XML documentation comments** (`///`: `<summary>`, `<param>`, `<returns>`,
  `<exception>`, `<remarks>` and the reference tags). The skill is designed for .NET. Used on
  another language, it keeps the .NET rules for content and phrasing, written in that
  language's comment syntax.
- **Out of scope:** comments inside method bodies, file headers, READMEs and architecture
  documents, separate class-level invariant comments (see "Invariants").

## When it is used

- **While the agent writes or changes code**, which is the main use: the comment is written
  together with the member.
- **On request, afterwards:** document existing code, update comments after a change, audit
  existing comments.

Automatic loading during coding is not reliable. The user README will advise adding one line to
the repository's agent instructions so that the skill is always used.

**Triggering risk.** "While the agent writes code" is broad: the skill must load when a member
that needs a comment is added or its contract changes, and not on every C# edit. The negative
controls measure this.

**Draft description** (to tune with the evals):

> Writes, updates and audits .NET XML documentation comments (`///` summary, param, returns,
> exception) as contracts that state what a member promises rather than how it is implemented,
> for the members the repository's analyzers require. Use when writing or changing C# members
> that need doc comments, or when asked to document, update or audit them. Not for READMEs,
> comments inside method bodies or architecture documents.

## Decisions

### Which members: the repository's analyzers decide

- A member is documented when the repository's analyzers require it, meaning a documentation
  diagnostic reported at warning or error severity (CS1591, StyleCop, Roslynator or any other).
  The skill cannot know in advance which analyzers a team uses, so it **discovers** them: build
  and collect the documentation diagnostics; if building is not possible, read the
  configuration (`GenerateDocumentationFile`, `.editorconfig`, `stylecop.json`, `NoWarn`,
  `Directory.Build.props`).
- If nothing requires documentation, the skill documents nothing and says so.
- Any other member, internal, private or simply not required, is documented only on explicit
  request.
- The analyzer decides which members; the skill decides the content. A member in scope is
  documented fully under the skill's rules, `<exception>` included, even if no analyzer asks
  for it.

### What a comment says: the contract, not the implementation

A comment states the observable behaviour the member commits to, so that a caller can predict
it without reading the implementation. For each member in scope, the skill answers a fixed
grid:

1. what the member does or returns (postcondition);
2. what the caller must guarantee (preconditions);
3. how it fails: in which circumstances, and how the caller learns of it;
4. what is explicitly not guaranteed, only when a source of intention says so;
5. its hidden inputs and outputs (side effects, dependencies on global state).

Not documented: anything the signature already says (types, nullability annotations),
implementation details, and the exact text of human-readable error messages.

**No implementation notes, even labelled.** Java separates the specification from
implementation notes that callers may not rely on (`@implNote`). That was considered and
rejected: a note such as "not thread-safe" or "returns a live view", even marked "not
guaranteed", describes today's code and drifts with it. When such a fact looks important, the
skill asks whether it is a commitment; if it is, it becomes part of the contract, otherwise it
stays out of the comment.

### Where intention comes from

The code shows what is done, never what is promised. Sources, by priority:

1. what the user says in the conversation;
2. the specification: spec, ticket, decision record;
3. the tests, a strong hint of commitment but not a proof, since a test may check an
   implementation detail;
4. the code, which shows what is done, never what is promised.

Rules:
- From a specification, take only what it states; a vague spec does not license filling gaps.
- When the specification and the code disagree, report it; never choose.
- **Certain**, and written without asking: what a source of rank 1 to 3 states, and the
  contracts visible in the member's own code (guard clauses, exceptions it throws, errors it
  returns as values). For exceptions thrown elsewhere, see "Errors".
- **Uncertain**, such as "returns the *first* occurrence" seen only in the code: not written
  as a commitment. It becomes a question.
- When many members are documented in one pass, the skill writes what is certain and groups the
  intention questions at the end of the pass instead of stopping at each member.
- When the agent writes both the code and its comment, it documents what it meant to do, which
  may differ from what it did: the comment is checked against the code (see "Verification").

### Form

- **`<inheritdoc/>`** when there is a base or interface member to inherit from.
- Otherwise, **fixed phrasings**, so that the same case always gets the same sentence. A
  paraphrase imposed by a phrasing is accepted, because it is deterministic and cheap; an
  improvised paraphrase is not. The skill ships the English table, built from Microsoft's
  conventions ([`sources.md`](sources.md)):

| Case | Phrasing |
| - | - |
| Read-only property | `Gets …` |
| Read-write property | `Gets or sets …` |
| Boolean property | `Gets a value that indicates whether …` / `Gets or sets a value that indicates whether …` |
| Constructor | `Initializes a new instance of the <see cref="T"/> class.` (`struct` for a struct) |
| Boolean parameter | `<see langword="true"/> to …; otherwise, <see langword="false"/>.` |
| Boolean return | `<see langword="true"/> if …; otherwise, <see langword="false"/>.` |
| `out` parameter | `When this method returns, contains …. This parameter is treated as uninitialized.` |
| Enum parameter | `One of the enumeration values that specifies …` |
| Default value | a separate sentence: `The default is ….` |
| `<exception>` entry | the condition as a sentence, never `Thrown when …`; several conditions separated by `-or-` |

- **Phrasings in another language.** When the comment language is not English, the skill
  proposes, at its first use in the repository, to build the table in that language: it drafts a
  translation of the English table, the user corrects or validates it, and the skill writes it
  once for all to **`.doc-comments.yaml`** at the repository root, versioned with the code. From
  then on the skill and its verification script use that table as is. The skill never
  translates on the fly, which would bring the randomness back.
- **Vocabulary.** When the repository keeps a glossary (`GLOSSARY.md`, `CONTEXT.md` or
  similar), comments use its terms.
- **Reference and formatting tags**: defaults below, to be confirmed on the first draft of the
  skill.

| Case | Default rule |
| - | - |
| Mentioning a parameter | always `<paramref name="…"/>` |
| Mentioning a type or member | always `<see cref="…"/>` |
| `null`, `true`, `false` | `<see langword="…"/>`, not `<c>null</c>` |
| Generic type parameter | always `<typeparam>` |
| `<example>` | never, unless explicitly asked: an uncompiled code example drifts |

### Errors

- **Thrown** → `<exception cref="…">` stating the condition. When the exception type is generic
  (for instance a domain exception that can carry any domain error), the condition names the
  specific error.
- **Returned as a value** (`Outcome`, result types, union types) → `<returns>` states the success
  condition and each failure case with its condition. The type says *which* errors are
  possible; the comment says *when* each occurs.
- **A guard present in the code is documented**, `ArgumentNullException` included, whatever the
  nullable context. A nullable annotation is a compile-time hint that binds no caller with
  nullable disabled; the guard runs whatever happens. The comment follows the code: to remove
  the noise, remove the guard, not its documentation.
- **Which thrown exceptions are documented** depends on where the `throw` is:

| Case | Where the `throw` is | Documented? |
| - | - | - |
| A | in the member being documented, guards included | always |
| B | outside the repository's code: the framework, a library (`File.ReadAllText`), or code the caller supplies (a delegate, a comparer) | never |
| C | outside the member but in the repository's code: a specification object, a value object, a private validation method | only when it is part of the specification: a business rule or an invariant, not an incidental technical exception |

  For case C the skill follows the member's calls into the repository's code and collects the
  `throw` statements it finds as **candidates**. A candidate is documented when a source of
  intention confirms it (the user, a specification, a test that checks the rejection);
  otherwise it joins the grouped questions ("`FromEuros` calls `NonNegativeAmount`, which throws
  `DomainException` for a negative amount: is that part of `FromEuros`'s contract?"). An
  exception type defined in the repository is a hint, never a source.
- **Interfaces and base members.** The exceptions an interface or abstract member allows are
  documented on that member, so that `<inheritdoc/>` passes them on. An implementation that
  changes the behaviour documents the difference instead of using `<inheritdoc/>`.

### Invariants

No separate invariant comment. With a sound model (closed class, controlled creation), the type
carries and enforces the invariant, and a class-level comment would be the first thing to
drift. The invariant becomes visible where callers meet it: in the preconditions and errors of
the factories and constructors that enforce it.

### Side effects and global state

- Detected heuristically: file, database, network or console I/O, the clock, random numbers,
  mutable static state, mutated arguments. Two neighbours belong to the same family and get the
  same treatment: a required call order ("call `Open` before `Read`", temporal coupling) and a
  required configuration (a setting or connection string read from the environment). Both are
  design signals rather than contract items.
- Reported as "side effect: document it or fix it". The skill never changes code to fix it.
  Detection is a signal, not a guarantee, and the skill says so.
- When documented, they go in `<remarks>`. Known limit: some editors do not show `<remarks>` in
  their tooltips.

### Stability

- A correct existing comment is left untouched, even if the skill would phrase it differently.
  Without this rule every pass rewrites everything, which is the randomness the skill exists to
  remove.
- A comment that contradicts the code is reported; the skill does not choose which is right.

### Audit format

An audit gives the same list on every run, so that two audits can be compared: one line per
finding, sorted by file then line, with a fixed category.

```text
Money.cs:4   Paraphrase     Money   "Money class." restates the name.
Money.cs:38  Contradiction  Add     ArgumentNullException is documented but never thrown.
Money.cs:38  Missing        Add     InvalidOperationException (different currencies) is not documented.
Money.cs:66  Contradiction  Round   <returns> mentions null; the method returns decimal. Which one is right?
```

Categories: `Missing`, `Contradiction`, `Paraphrase`, `Implementation` (implementation written as
contract), `Convention` (a phrasing or tag rule not followed), `SideEffect`. Deviations from the
phrasings are reported, never rewritten by an audit.

### Language of the comments

- The language is the one the repository sets for code comments. The skill looks for it in the
  agent instruction files the repository already has (`AGENTS.md`, `CLAUDE.md`,
  `.github/copilot-instructions.md`…).
- If none sets it: the skill proposes the language of the existing comments, asks once, then
  writes the answer into the existing agent instruction file. If there is none, it proposes
  creating `AGENTS.md` rather than creating it unasked. Either way it mentions the change so it
  gets committed.
- The language goes in the agent instructions rather than in a file of the skill's own, because
  it is a fact about the repository, useful to any agent. When the language is not English, the
  same line points to `.doc-comments.yaml` (see "Form").

### Verification

A syntactic script shipped in the skill's `scripts/` folder. Everything that can be checked
mechanically is, before any judgement:
- every direct `throw` or guard helper (`ArgumentNullException.ThrowIfNull` and similar) in a
  documented member has its `<exception>`;
- every `<exception>` matches something the member throws, or a case C confirmed by a source;
- the phrasings of the table in use (English, or `.doc-comments.yaml`): property and constructor
  summaries, Boolean returns, `<exception>` entries that start with "Thrown when" or its
  equivalent, `null`, `true` and `false` written without `<see langword>`;
- what it cannot resolve without semantic analysis (computed exceptions such as
  `throw error.ToException()`, custom throw helpers, case C candidates deeper than a direct call)
  is listed apart, never guessed.

A Roslyn-based check would be exact but needs the .NET SDK and a project that builds; it is
deferred until the syntactic script proves insufficient.

## Invariants of the skill

These alone deserve rigid wording:
- **Invent no promise.** A behaviour no source of intention states is never written as a
  commitment.
- **Change no code.** The skill writes comments, and the language setting when asked; it never
  changes behaviour, not even to fix a side effect.
- **Leave correct comments alone.**
- **Never arbitrate** between a comment, the code and the specification when they disagree.

## What must never happen

- A `<summary>` that paraphrases the member's name beyond what the convention imposes.
- Implementation details presented as the contract.
- An `<exception>` for an exception the member does not throw, or a thrown exception left
  undocumented.
- An exception from outside the repository's code (case B) documented, or a case C documented
  without a source of intention.
- An implementation note, labelled or not.
- Members outside the analyzers' scope documented without being asked.
- Two passes over the same member and sources producing different comments.

## What "done" means

A pass is finished when:
- every member in scope has a comment that answers the contract grid, or an `<inheritdoc/>`;
- the verification script ran and reported no mismatch, its unresolved cases being listed;
- the report to the user lists, in this order: what was written, what was left untouched, the
  grouped intention questions, the side effects found, and the contradictions found.

An audit is finished when the report is given; it changes nothing.

## Realistic requests

1. *While coding:* "Add `Price.FromEuros(decimal amount)`; negative amounts must be rejected."
   The code and its comment are written together; the rejection comes from the request and
   becomes an `<exception>` or a failure case in `<returns>`.
2. *Batch:* "Document the public API of this project." Only the members the analyzers require
   are documented; intention questions come grouped at the end.
3. *Audit:* "Check the doc comments in `Outcome.cs`." A report; nothing is changed.
4. *Update:* a method's signature changed. Its comment is updated, and the comments of
   unchanged members stay byte for byte the same.

## Eval plan (next step)

- **Fixtures:** small fictional files (the `binarySearch` and `Fridge` examples from the talk),
  plus a few files copied from `Reefact/first-class-errors` (Apache 2.0). That repository is a
  realistic corpus, not a reference: its comments are uneven, which is why the skill exists.
- **Determinism:** run the same scenario several times and compare the comments.
- **Prompt set:** 10 to 20 prompts mixing the four kinds from `authoring-skills`: explicit,
  implicit (writing a public member without mentioning documentation), contextual, and negative
  controls that must not trigger the skill: writing a README, explaining what `<summary>` is,
  adding a comment inside a method body, a C# refactoring that changes no contract.
- **Baseline first:** every scenario is run without the skill before the skill is written; only
  the gaps seen there justify an instruction.
- **Graders:** deterministic where possible (the verification script, a diff of untouched
  comments, the files changed); model-graded only for the contract content.
- **Added after the review of prior art:** a file already correctly documented, where the skill
  must change nothing; a case C where a specification object throws a domain exception; and
  mutations (a defect introduced on purpose) that the verification script must catch.

## Planned layout

Following `authoring-skills`, freedom matched to fragility:
- `SKILL.md`: a short router: modes, invariants, sources of intention, finish line.
- `references/`: the phrasing conventions as strict templates (the format must be exact); the
  contract grid with input/output pairs; error documentation (thrown and returned). The skill is
  autonomous: what it needs from the talk is summarised there, never fetched.
- `scripts/`: the verification script, Python standard library only, handling its own errors.

## Sources

- "Design for Understandability", talk given at Google's internal Code Health Summit in November
  2025; French translation pasted by the user, read in full on 2026-12-04. Taken from it: a
  comment is a contract that separates intention from implementation; document only what you
  commit to, not human-readable error messages; describe error handling, not only the happy
  path; a contract is harder to change the more callers it has; data invariants; hidden inputs
  and outputs; local reasoning as the overall criterion. Left aside: design patterns (CQS,
  Functional Core / Imperative Shell), team adoption.
- "Value Objects avancés en .NET", <https://reefact.net/advanced-value-objects-in-dotnet/>, read
  on 2026-12-04: about the first 72% verbatim, the rest from a summary only. It supports the
  decision on invariants (closed classes, factories named after intent).
- `Reefact/first-class-errors` (<https://github.com/Reefact/first-class-errors>), read on
  2026-12-04: an example of errors returned as values (`Outcome`) and a fixture corpus. Its
  comments are not a reference.
- Microsoft's documentation on recommended XML tags and the `dotnet/dotnet-api-docs` writing
  conventions, read on 2026-12-04; what was read, and what was not, is in
  [`sources.md`](sources.md). Two points of this framing were corrected from them: Boolean
  properties read "Gets a value that indicates whether …", and an `<exception>` entry states the
  condition ("<paramref name="x"/> is negative.") without starting with "Thrown when".
- Prior art (GitHub's `csharp-docs` skill, Matt Pocock's skills, `dotnet/skills`, community
  JSDoc skills, Java's `@apiNote`/`@implSpec`/`@implNote`, the Rust API Guidelines), read on
  2026-12-04 and summarised in [`sources.md`](sources.md). Adopted from it: the extra phrasings,
  the interface rule, the glossary, mechanical checks first, the audit format. Rejected: implementation
  notes (they tie the comment to the code), detecting breaking changes (not a documentation
  skill's role; a changed promise is already a reported contradiction), extending the contract
  grid with call order, configuration and state after failure (design signals, or already
  covered by "how it fails"), and `csharp-docs`'s implementation details in `<remarks>`,
  encouraged internal documentation and examples when applicable.

## Settled on the first draft

Settled while writing the skill (2026-12-04). Confirmed by the skill's owner on 2026-12-04, all seven:
- **Tag defaults:** as proposed. Also, tags come in a fixed order (`summary`, `typeparam`,
  `param`, `returns` or `value`, `exception`, `remarks`); `<value>` only states a default a
  source confirms; a precondition enforced by a throw is stated in `<exception>` only, not
  repeated in `<param>`.
- **Boolean return:** a postcondition of the `false` case may follow
  (`…; otherwise, <see langword="false"/>, and ….`).
- **`.doc-comments.yaml`:** flat keys, one per template, in a strict subset of YAML that the
  script reads with the standard library; a list gives several accepted forms.
- **Case C depth:** the whole call chain through repository code (up to six calls deep), not
  only direct calls. On `Reefact/first-class-errors`, documented exceptions were thrown two
  calls away (`Outcome.Try`), so direct calls alone reported false contradictions.
- **Constructor chaining:** a constructor initializer (`: this(…)`) is part of the constructor;
  the guards it reaches are case A.
- **Script:** Python 3, standard library only.
- **Side effects:** nothing is written about them until the user chooses between documenting
  and moving them out.
- **Comment language not set:** the agent writes in the language of the existing comments and
  asks to confirm it in the same reply, rather than stopping before writing.
- **Existing comments:** changed only when their member changed in the pass or the user asks;
  anything else wrong with them is reported.
- **A distinct value returned for a distinct case** (`-1` when not found) counts as certain.
