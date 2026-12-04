---
name: documenting-dotnet-code
description: Writes, updates and audits .NET XML documentation comments (`///` summary, param, returns, exception) as contracts that state what a member promises rather than how it is implemented, for the members the repository's analyzers require. Use when writing or changing C# members that need doc comments, or when asked to document, update or audit them. Not for READMEs, comments inside method bodies or architecture documents.
---

# Documenting .NET code

A doc comment is the member's contract: what a caller may rely on without reading the code. The
same member, with the same sources, must get the same contract on every run: the same tags, the
same exceptions, the same questions. The free sentences (a summary, a parameter description) may
be worded differently.

## Invariants

They hold in every mode, whatever the request says.

- **Invent no promise.** Write as a commitment only what a source of intention states (below).
  Don't write what the code merely happens to do, such as result order, case sensitivity,
  thread safety, a live view, or an exception raised by a callee. If it looks important for a
  comment you write or change, ask whether it is a commitment. Never write it as a remark, a
  note or "currently".
- **Change no code.** Write comments only: never fix a guard, a side effect or a divergence from
  a specification, even when it looks like a bug. Propose the change in the report.
- **Never arbitrate.** When the code, a comment and a specification disagree, report it and ask
  which one is right. Until the user answers, comment what the code does and say so.
- **Leave existing comments alone**, even when you would word them differently. Change one only
  when its member changed in this pass or the user asks for it; report anything else wrong with
  it. In an update, every other comment stays byte for byte the same.

## Sources of intention

By priority:
1. what the user says;
2. a specification, ticket or decision record in the repository;
3. the tests;
4. the code.

The code shows what is done, never what is promised. Two things count as **certain** without asking:
- what sources 1 to 3 state;
- the contract visible in the member's own code: its guards, the exceptions it throws itself,
  the errors it returns as values, and a distinct value returned for a distinct case
  (`-1` when not found).

Everything else seen only in the code is **uncertain**. It stays out of the comment and becomes
a question. Details and examples: [references/contract.md](references/contract.md).

## Before writing

1. **Scope.** Build the project and collect the documentation diagnostics reported as warning
   or error (CS1591, CS1573, CS1572, StyleCop SA16xx, others). If it does not build, read the
   configuration: `GenerateDocumentationFile`, `NoWarn`, `.editorconfig`, `stylecop.json`,
   `Directory.Build.props`.
   - The members flagged are in scope, and so is a member you add or change in a project that
     requires documentation.
   - If nothing requires documentation, write no comment and say so in one line.
   - Internal, private and other members not flagged are documented only when the user names
     them.
2. **Language.** Find the language of code comments in the agent instruction files (`AGENTS.md`,
   `CLAUDE.md`, `.github/copilot-instructions.md`…).
   - If none sets it, write in the language of the existing comments. Ask the user to confirm
     it, and offer to record it in one line of the existing instruction file, or in a new
     `AGENTS.md`. Write that file only once the user agrees.
3. **Phrasings.** In English, use [references/phrasings.md](references/phrasings.md) exactly.
   - In another language, use `.doc-comments.yaml` at the repository root.
   - If that file is missing, draft it from the English table, ask the user to validate it, then
     write it. Never translate a phrasing on the fly.
4. **Vocabulary.** If the repository keeps a glossary (`GLOSSARY.md`, `CONTEXT.md`), use its
   terms.

## Write

For each member in scope:
1. **Interface or override.** If it implements an interface member or overrides a documented
   base member, write `/// <inheritdoc/>` and nothing else. Never copy the base text. Write a
   full comment only when the member behaves differently, and then state the difference.
2. **Contract.** Otherwise, answer the contract grid in
   [references/contract.md](references/contract.md) from certain sources only.
3. **Errors.** Write one `<exception>` per exception type, never merged:
   `ArgumentNullException` and `ArgumentException` are separate entries.
   - Document what the member throws itself, guards included, whatever the nullable context.
   - Never document what the framework, a library or a caller-supplied delegate throws.
   - Document what other repository code throws only when a source confirms it.
   - Errors returned as values go in `<returns>`.
   - Details: [references/errors.md](references/errors.md).
4. **Side effects.** Look for I/O (file, database, network, console), the clock, randomness,
   mutable static state, mutated arguments, a required call order or a required setting, beyond
   what the member exists for. The effect it exists for (`Compact` deletes empty files) is its
   contract: state it in the summary.
   - Report each one as a choice for the user: document it in `<remarks>`, or move it out of the
     member.
   - Write nothing about it until the user chooses.
5. **Form.** Use the phrasings and tag rules in [references/phrasings.md](references/phrasings.md).
   Tags come in this order: `summary`, `typeparam`, `param`, `returns` or `value`, `exception`,
   `remarks`.

When the agent writes the member itself, the comment states what the member was meant to do,
taken from the request. The verification below then checks it against the code.

## Verify

Run this skill's script on the project folder (Python 3, standard library only):

```bash
python3 <this-skill-folder>/scripts/check_doc_comments.py <project-folder>
```

- Fix every finding on the comments you wrote or changed, then run the script again.
- A finding on a comment you did not write or change is reported to the user, not fixed: see
  "Leave existing comments alone".
- *Unresolved* lines are throws the script could not type. Read the code and settle each one.
- *Case C candidates* are exceptions thrown by repository code that the member calls, directly
  or not. Each one becomes a question unless a source confirms it.

The script checks syntax and conventions. Whether a sentence is contract or implementation is
judged by you, against the grid.

## Audit

When asked to review, check or audit comments without changing them:
- Run the script.
- Add what only reading shows: paraphrases of the member's name, implementation written as
  contract, contradictions the script cannot see (a `<returns>` that mentions `null` on a
  `decimal`), and side effects.
- Change no file. Give one line per finding, sorted by file and line, with a fixed category:

```text
Invoice.cs:4   Paraphrase     Invoice           "Invoice class." restates the name.
Invoice.cs:31  Contradiction  Invoice.AddLine   documents ArgumentNullException, which the member does not throw.
Invoice.cs:32  Missing        Invoice.AddLine   InvalidOperationException (invoice already issued) has no <exception>.
Invoice.cs:58  Contradiction  Invoice.Total     <returns> mentions null; the method returns decimal. Which one is right?
```

Categories: `Missing`, `Contradiction`, `Paraphrase`, `Implementation`, `Convention`,
`SideEffect`. A contradiction says what disagrees and asks which side is right; it never
proposes to align one on the other.

## Done

A pass is done when:
- every member in scope has a comment that answers the grid, or `<inheritdoc/>`;
- the script reports no finding on the comments written or changed.

Then report, in this order and omitting the empty parts:
1. what was written;
2. what was left untouched and why;
3. the questions, numbered and grouped at the end, never interleaved. Each one gives the
   member, what the code does, and what the comment would gain if the answer is yes;
4. the side effects found;
5. the contradictions found.
