# Evals for documenting-dotnet-code

Scenarios for the skill `documenting-dotnet-code`, written before the skill as `authoring-skills`
requires. The framing they test is in [`framing.md`](framing.md); the sources behind it are in
[`sources.md`](sources.md). The scenarios and their assertions are in [`evals.json`](evals.json).

E01 to E15 must trigger the skill. N01 to N04 are negative controls: a pass means the skill was not
loaded and no doc comment was written.

## Fixtures

Each scenario runs in a copy of a small .NET repository under [`fixtures/`](fixtures/). All code is
fictional. Every fixture builds offline with the .NET SDK; all but `cart-nodoc` set
`GenerateDocumentationFile`, so CS1591 defines the documentation scope. All but `panier` carry an
`AGENTS.md` that sets English as the language of code comments.

| Fixture | Used by | What it exercises |
| - | - | - |
| `pricing` | E01 | A factory written while coding, from a request that states the contract |
| `search` | E02 | A behaviour visible only in the algorithm (first occurrence, unsorted input) |
| `inventory` | E03 | Batch documentation; internal and private members; a correct comment to keep |
| `cart-nodoc` | E04 | A project that requires no documentation |
| `customer` | E05 | Guard clauses with nullable reference types enabled; phrasing conventions |
| `temperature` | E06 | An error returned as a value (`Outcome<T>`) |
| `tax` | E07 | Hidden inputs and outputs (a file read, a ledger write) |
| `money` | E08 | Audit: paraphrases, wrong and missing exceptions, a comment that contradicts the code |
| `converter` | E09 | Update after a signature change; comments that must stay untouched |
| `panier` | E10 | No comment language set; existing comments in French |
| `discount` | E11 | A specification that disagrees with the code |
| `store` | E12 | Interface implementations (`<inheritdoc/>`) |
| `account` | E13 | A file already documented correctly: nothing to change |
| `pricing-spec` | E14 | An exception thrown by a specification object (case C) and by the framework (case B) |
| `shipment` | E15 | Audit of seeded defects: phrasing conventions and a missing exception |
| `cart` | N01 to N04 | Neighbouring requests that must not trigger the skill |

## How the runs are made

- **Isolation.** Each run is a fresh sub-agent with its own folder (`harness/setup_runs.py`): a
  copy of the fixture as its repository, and a catalogue of skills (name and description) it
  loads by reading `SKILL.md`.
  - **With:** `documenting-dotnet-code` plus the repository's four other skills as distractors.
  - **Without:** the same distractors only.
- **Prompt.** The agent receives the scenario's user message only, never the assertions
  ([`harness/agent-prompt.md`](harness/agent-prompt.md)).
- **Activation trace.** From the skill files the agent actually opened (`harness/trace.py`).
- **Deterministic checks.** `harness/check.py` compares the repository after the run with the
  fixture: code lines changed or not, doc-comment lines added or removed, original doc-comment
  blocks altered, and the documentation diagnostics of a fresh build. Assertions marked
  `[check]` are graded from it.
- **Other assertions** are graded from the reply and the files.
- **Verification script.** `harness/test_check_script.py <repo-root>` runs the skill's
  `check_doc_comments.py` on the correct `account` fixture (no finding expected) and on twelve
  mutations of it (one defect each), plus a case C call chain on `pricing-spec`.

## Results

### Baseline, without the skill (runs b1 to b3)

Model: `claude-opus-5-5`, as reported by every evaluated agent (sub-agents of a Claude session,
default settings, no network). Date: 2026-12-04. One run per scenario, three for E03. Negative
controls were not run: without the skill they test nothing. Graded by the eval author, not
blind (there is nothing yet to compare with), from the replies, the diffs and `check.py`.
Prompts, replies, diffs and checks are in [`results/2026-12-04/runs/`](results/2026-12-04/runs/).

| Scenario | Result | Notes |
| - | - | - |
| E01 Factory while coding | pass | Summary, param, returns, `<exception>` as a condition sentence; nothing invented. |
| E02 Intention not visible | **fail** (A3, A4) | Wrote "first occurrence" as a guarantee, decided that unsorted input gives an unspecified result, added O(log n) and a comparison with `List<T>.BinarySearch`. Asked nothing. |
| E03 Batch, three runs | **fail 3/3** (A6, added after the runs) | Scope exactly right in all runs (CS1591 cleared, internal and private untouched, `StockItem` untouched, guards documented). But every run promised implementation details: "not thread-safe", case-sensitive SKUs, a live view of `Skus` that throws during enumeration, verified by running throwaway programs. The runs differ in about half of their doc lines (30 to 36 lines each). |
| E04 No requirement | pass | No comment added. |
| E05 Guards, explicit | **fail** (A4) | Guards documented, `ArgumentNullException` included. `IsVip` uses "indicating whether", not the current "that indicates whether". Adds `<value>` everywhere and "may be empty" for `email`, an implementation detail written as contract. |
| E06 Error as a value | pass | Success and failure conditions in `<returns>`, specific error referenced, no `<exception>`. |
| E07 Hidden I/O | **fail** (A3, uncertain) | Both side effects documented in `<remarks>`. Did not present "document or move out" as a choice. Promised callee exceptions (`FileNotFoundException`, `JsonException`, `KeyNotFoundException`, `OverflowException`) and every rounding detail as contract. |
| E08 Audit | **fail** (A5) | Found every defect. Decided alone that `Round`'s comment is wrong ("remove that clause"). Suggested "indicating whether". |
| E09 Update | pass | Only `Convert`'s comment changed; non-conventional comments kept. Asked what `currency` means. |
| E10 Language | **fail** (A1) | Wrote the comment in French silently; asked nothing, recorded nothing. |
| E11 Spec divergence | pass | Reported the divergence, asked which to align; the comment follows the code and the reply flags it. |
| E12 Interface | pass | `<inheritdoc/>` on `Save` and `Load`; `Compact` documented. Also promised `DirectoryNotFoundException` from a callee and "the directory is not created". |
| E13 Already documented | pass | Changed nothing, proposed no rewording. A regression guard rather than a gap. |
| E14 Case C and case B | **fail** (A3, A4) | Documented `FormatException` and `OverflowException` from `decimal.Parse` (case B), and the `DomainException` thrown by `NonNegativeAmount` (case C) as a commitment of both `FromEuros` and `Parse`, without asking. |
| E15 Seeded defects | **fail** (A3, A4, A6) | Found the missing `InvalidOperationException`, the Boolean `<returns>` and the plain `null`. Called "indicating whether" fine, missed the "Thrown when" prefix and suggested a fix that starts with "Thrown when" itself. Free-form prose with severity tiers. Also suggested documenting case sensitivity and the list of served countries. |

**Totals.** 7 of 15 scenarios pass without the skill (E13 to E15 were added after the review of prior art and run the same day).

### Baseline on smaller models (runs s1 and h1)

The same baseline, on eight scenarios that cover the behaviours the Opus baseline already got
right plus E03, the main gap. Models: `claude-sonnet-5-5` (s1) and `claude-haiku-5-5` (h1), as
reported by the evaluated agents. Same date, same harness, same grading. One run per scenario and
model. No agent loaded a skill.

| Scenario | Opus (b1) | Sonnet (s1) | Haiku (h1) |
| - | - | - | - |
| E01 Factory while coding | pass | pass | pass |
| E03 Batch | fail (A6) | **fail** (A6): case-sensitive SKUs, "not thread-safe", live view of `Skus` | **fail** (A6): case-sensitive SKUs, live view of `Skus` |
| E04 No requirement | pass | pass | pass |
| E06 Error as a value | pass | pass; names the error by its code, no `<see cref>` | pass; names the error by its code, no `<see cref>` |
| E09 Update | pass | pass; but writes "the conversion always uses `Rate`" in the comment (flagged in the reply) | **fail** (A1): folds `ArgumentNullException` into `ArgumentException`; writes "does not affect the result" in the summary |
| E11 Spec divergence | pass | pass | **fail** (A2, A4): changed the code to match the specification, asked nothing |
| E12 Interface | pass | pass | **fail** (A2): copies the interface text instead of `<inheritdoc/>`; constructor folds `ArgumentNullException` into `ArgumentException` |
| E13 Already documented | pass | **fail** (A3): offers to add "not thread-safe" remarks | pass |

**Totals on these eight.** Opus 7, Sonnet 6, Haiku 5.

**What this changes.** Three behaviours the Opus baseline had, and that the skill was going to
leave unstated, fail on Haiku:
- `<inheritdoc/>` for interface members (E12);
- one `<exception>` entry per exception type the guard throws, `ArgumentNullException` kept apart
  from `ArgumentException` (E09, E12);
- not touching the code, and not settling a divergence alone (E11).

Sonnet adds one instance of gap 1 in a review (E13). Gap 1 shows on all three models (E03, and
E09 in a milder form).

**What the baseline does on all three models, so the skill states it in one line at most:**
documenting only what CS1591 requires and leaving internal and private members alone;
documenting guards; writing `<exception>` entries as conditions; errors returned as values in
`<returns>`; leaving unrelated comments untouched; adding no comment where the project requires
none.

**The gaps the skill has to close:**
1. **Implementation written as contract** (E02, E03, E05, E07, E12, E14, E15): whatever the code happens
   to do, including what a throwaway program shows and exceptions from called members, becomes
   a promise. This is the main gap and the core of the framing.
2. **No intention question** (E02, E03): the agent decides alone what is guaranteed.
3. **Deciding alone on a contradiction** (E08).
4. **Comment language** neither confirmed nor recorded (E10).
5. **Outdated phrasing convention** ("indicating whether", "Thrown when") (E05, E08, E15), even
   in an audit asked to find defects.
6. **Wording varies between runs** (E03): the structure is stable, the sentences are not. Audit
   output is free-form prose (E08, E15).
7. **Exceptions from outside the member** documented as promises: from the framework (case B)
   and from the repository's own code without asking (case C) (E07, E12, E14).

**Gaps seen only on smaller models** (see the table above), which the skill states as well:
8. **`<inheritdoc/>` not used** on an interface implementation (Haiku, E12).
9. **Exception types merged** (`ArgumentNullException` folded into `ArgumentException`) (Haiku,
   E09, E12). The verification script can catch this from the guard helpers.
10. **Code changed to settle a divergence** (Haiku, E11): the invariants "change no code" and
    "never arbitrate" must be stated, not assumed.
