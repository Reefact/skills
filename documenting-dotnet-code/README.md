# documenting-dotnet-code

A skill that writes, updates and audits **.NET XML documentation comments** (`///` with `summary`,
`param`, `returns`, `exception`) as **contracts**: what a caller may rely on without reading the
code, never how the code happens to work today.

> The instructions the agent actually follows are in [`SKILL.md`](SKILL.md), which is the source
> of truth. This file is documentation for people.

## Purpose

An agent that documents a method reads its body and writes down what it sees. A comment that says
"returns the first match" or "SKUs are case-sensitive" then looks like a promise, although nobody
decided it. The next maintainer cannot tell a promise from an accident, and a refactoring that
changes the accident breaks callers who relied on the comment.

This skill separates the two:

- what the **code itself** states is written without asking: guards, the exceptions the member
  throws itself, errors returned as values, a distinct value for a distinct case (`-1` when not
  found);
- everything else seen only in the code is **never written**. It becomes a numbered question at
  the end of the report: "Is this a commitment? If yes, the comment will say …".

When the same member is documented twice from the same sources, the contract is the same: the same
tags, the same exceptions, the same questions. Free sentences (a summary, a parameter description)
may be worded differently.

## Features

- **Writes** the comments of the members the build asks for (CS1591 and related diagnostics), or
  of the members you add or change. It builds the project to find out; internal and private members
  are left alone unless you name them.
- **Updates** a comment when its member changed (a new parameter, a new guard), and leaves every
  other comment byte for byte the same.
- **Audits** without changing a file. It gives one line per finding, sorted by file and line, each
  with a fixed category: `Missing`, `Contradiction`, `Paraphrase`, `Implementation`, `Convention`,
  `SideEffect`.
- **Uses `<inheritdoc/>` alone** for an interface implementation or an override, and writes a full
  comment only when the member behaves differently.
- **One `<exception>` per exception type.** `ArgumentNullException` and `ArgumentException` are
  separate entries, as a caller catches them separately.
- **Fixed phrasings**, following Microsoft's .NET conventions: "Gets …", "Gets a value that
  indicates whether …", "Initializes a new instance of the … class.", "`true` if …; otherwise,
  `false`." Never "Thrown when". In another language, they come from a `.doc-comments.yaml` at the
  repository root.
- **A verification script** (`scripts/check_doc_comments.py`, Python 3, standard library only)
  checks the syntax and the conventions of the comments the agent wrote, and lists exceptions
  thrown by other repository code that the agent must ask about.

### What never bends

- **No invented promise.** Result order, case sensitivity, thread safety, a live view, rounding,
  an exception raised by a called method: a question, not a sentence.
- **No code change.** The skill writes comments only. A guard that looks missing, a divergence
  from a specification: reported, never fixed.
- **No arbitration.** When the code, a comment and a specification disagree, the agent reports it
  and asks which one is right. Until you answer, the comment describes what the code does, and
  the report says so.
- **Existing comments are left alone**, even badly worded ones, unless their member changed in
  this pass or you ask. Anything wrong with them is reported.

### What counts as a source

A source of intention is where a promise comes from. By priority:
1. what you say in the conversation, including your answers to the questions;
2. a specification, ticket or decision record in the repository;
3. the tests;
4. the code.

The code shows what is done, never what is promised, so it is the weakest source. It is still
*certain* for the member's own guards, its own `throw`, its errors returned as values and a distinct
value for a distinct case. Anything else seen only in the code is uncertain, and becomes a
question unless a source of rank 1 to 3 states it. An existing comment is not a source: it is
checked against these, and reported when it disagrees.

### Where an exception is documented

| Where the `throw` is | Documented? |
| - | - |
| In the member itself, guards included (`ThrowIfNullOrWhiteSpace` gives two entries) | Always |
| In the framework or a library (`decimal.Parse`, a dictionary indexer), or in a delegate you pass | Never, unless you ask |
| In another method of your repository (a specification, a value object) | Only if a source confirms it; otherwise a question |

### Side effects

A file read, a ledger write, the clock, a required call order: the agent reports each one as a
choice, *document it in `<remarks>`* or *move it out of the member*, and writes nothing about it
until you choose. The effect the member exists for (`Compact` deletes empty files) is not a side
effect: it goes in the summary.

### Path of one pass

```mermaid
flowchart TD
    U["Request: document, update or audit"] --> A{"Audit only?"}
    A -->|"Yes"| AU["Run the script, add what only reading shows"]
    AU --> AR["One line per finding, no file changed"]
    A -->|"No"| S["Build: which members need a comment?"]
    S --> L["Language and phrasings"]
    L --> W["For each member: inheritdoc, or contract from certain sources"]
    W --> V["Run the verification script, fix findings on written comments"]
    V --> R["Report: written, untouched, questions, side effects, contradictions"]
    AR --> R
    R --> Q["You answer the questions"]
    Q -->|"Answer = source of intention"| W
```

## Prerequisites

- An agent that supports Agent Skills and can run shell commands.
- The .NET SDK, so that the agent can build the project and read the documentation diagnostics.
  The project should set `GenerateDocumentationFile`; if nothing requires documentation, the skill
  writes no comment and says so.
- Python 3 for the verification script (standard library only, no installation).
- Optional: an agent instruction file (`AGENTS.md`, `CLAUDE.md`, …) stating the language of code
  comments. Without one, the skill follows the existing comments and asks you to confirm.

## Examples of use

### Document a class

You ask: "Document the public API of `Inventory`." The class has two guards and a property that
returns the dictionary's keys.

```csharp
public void Add(string sku, int quantity)
{
    ArgumentException.ThrowIfNullOrWhiteSpace(sku);
    ArgumentOutOfRangeException.ThrowIfNegativeOrZero(quantity);
    _quantities[sku] = Count(sku) + quantity;
    _cache.Invalidate(sku);
}

public IReadOnlyCollection<string> Skus => _quantities.Keys;
```

The agent writes what the guards state, and nothing else:

```csharp
/// <summary>
/// Adds a quantity of a stock-keeping unit to the inventory.
/// </summary>
/// <param name="sku">The stock-keeping unit to add.</param>
/// <param name="quantity">The quantity to add.</param>
/// <exception cref="ArgumentNullException"><paramref name="sku"/> is <see langword="null"/>.</exception>
/// <exception cref="ArgumentException"><paramref name="sku"/> is empty or consists only of white-space characters.</exception>
/// <exception cref="ArgumentOutOfRangeException"><paramref name="quantity"/> is zero or negative.</exception>
```

and ends its report with questions, grouped:

```text
1. Add and Count compare SKUs exactly, so "ab-1" and "AB-1" are different. A private Normalize
   method (trim, upper-case) exists but nothing calls it. Should SKUs be normalized? If exact
   matching is the rule, the sku parameters will say so.
2. Skus returns the dictionary's key collection, so it reflects later Add calls. Is that a
   commitment, or may it become a snapshot? If it is one, the summary will say so.
3. Add computes Count(sku) + quantity unchecked, so a large total wraps to a negative number.
   Should Add throw instead? That would be a code change, which I did not make.
```

Your answers are a source of intention: the agent applies them in the same session.

### Audit comments

You ask: "Review the doc comments in `Money.cs`, don't change anything." The reply is one line per
finding:

```text
Money.cs:4   Paraphrase     Money          "Money class." only repeats the type name.
Money.cs:39  Contradiction  Money.Add      The comment documents ArgumentNullException; the method has no null check.
                                           Which one is right?
Money.cs:40  Missing        Money.Add      InvalidOperationException (currencies differ) has no <exception>.
Money.cs:66  Contradiction  Money.Round    <returns> mentions null; the method returns decimal. Which one is right?
```

A contradiction states what disagrees and asks which side is right. It never proposes to align
one on the other.

### Write the comment of a method you are adding

You ask for a new method. The agent writes it and documents it with what your request said it
should do, then runs the verification script against the code. A request that states the contract
("negative amounts must be rejected") is a source of intention; the guard in the code alone is
enough for the exception entry.

### Other languages

If the repository's comments are in French and no instruction file says so, the agent writes in
French, asks you to confirm, and offers to record the language in one line of an `AGENTS.md`. It
also drafts a `.doc-comments.yaml` (translations of the fixed phrasings) for you to correct. It
writes neither file until you agree.

## Interactions with other skills

None required. The skill is self-contained. It does not hand work to another skill, and it needs
none installed.

## Known limitations

These come from the evals in [`evals/documenting-dotnet-code/`](../evals/documenting-dotnet-code/)
(15 scenarios and 4 negative controls, run on `claude-opus-5-5`, `claude-sonnet-5-5` and
`claude-haiku-5-5`, 2026-12-04; one run per scenario and model, three for the batch scenario).
They are an author's tests, not a benchmark.

- **Without the skill, 7 of 15 scenarios passed on Opus.** With the first draft of the skill, 14
  passed. After three fixes, every scenario has a passing result on the final text: Opus 15 of 15
  and the four negative controls, Sonnet 8 of 8 and Haiku 8 of 8 on their set of eight scenarios.
  The results of different scenarios come from different runs, not from one complete run, and
  the six earliest re-runs predate a one-sentence change to the opening of `SKILL.md`.
- **Smaller models** were tested on eight scenarios only. Without the skill, Sonnet passed 6 and
  Haiku 5. The skill closes gaps the baseline had on Haiku: it copied interface text instead of
  using `<inheritdoc/>`, merged exception types, and changed code to settle a divergence. Haiku
  did not read the skill in two of its eight runs (E01, E04): in E01 the comment then repeated a
  precondition in `<param>`.
- **The wording is not identical from run to run.** Over three runs of the same scenario, the
  contract was the same (tags, exceptions, questions); 2 to 9 of 22 comment lines differed in
  sentences that carry no commitment ("Returns" or "Gets" the quantity). Without the skill,
  runs also differed in what they promised.
- **The skill made no difference where the baseline was already right**: documenting only the
  members CS1591 requires, documenting guards, leaving unrelated comments alone, adding no comment
  where nothing requires one, returning errors as values in `<returns>`. In a project that needs no
  documentation, Sonnet and Haiku did not load the skill at all; the result was correct anyway.
- **A unit can slip in.** In one run, the agent wrote "in cents" in `<returns>` from the name
  `AmountInCents`, where another run had asked whether it was a commitment. One run is not enough
  to change the skill; if it happens again, "unit" will join the list of things the skill asks
  about.
- **Questions can be too many.** The skill asks about behaviour it cannot confirm. On a correct,
  unchanged file it now asks nothing, but on new code a long list of questions is normal.
- **The verification script is syntactic.** It has no compiler. It recognises calls by name, so a
  call through an interface or a virtual member may be missed, and it lists as *unresolved* what it
  cannot type. Whether a sentence is a contract or an implementation detail is judged by the
  agent.
- **Templates for classes, enums, fields, events and operators are missing.** The Microsoft
  conventions for these were not read; the skill gives no fixed phrasing for them.
- **English phrasings only are built in.** Another language needs the `.doc-comments.yaml`
  validated by you at first use.
- **Not covered:** READMEs, comments inside method bodies, architecture documents, and the
  language of identifiers.
