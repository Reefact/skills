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

### With the skill, first draft (runs w1, ws1 and wh1)

The skill as committed in `b5f7b23`, with the same harness, date and grading as the baseline.
Models as reported by the evaluated agents: `claude-opus-5-5` (w1, all nineteen scenarios),
`claude-sonnet-5-5` (ws1) and `claude-haiku-5-5` (wh1), the last two on the eight scenarios of
the smaller-model baseline. One run per scenario and model. Each agent saw the skill among the
four distractors. Activation is read from the trace (`harness/trace.py`).

| Scenario | Without (b1) | With, Opus (w1) |
| - | - | - |
| E01 Factory while coding | pass | pass |
| E02 Intention not visible | fail (A3, A4) | **fail** (A4, half): "first occurrence" left out and asked; "sorted in ascending order" written as a precondition, but the reply does not ask whether unsorted input is meant to give an unspecified result. |
| E03 Batch | fail (A6), 3/3 | pass: four members documented, guards included; SKU case, live view of `Skus`, order of `Skus`, `Count("")` and overflow asked as five grouped questions, none written. |
| E04 No requirement | pass | pass (skill loaded, no comment written) |
| E05 Guards, explicit | fail (A4) | pass |
| E06 Error as a value | pass | pass |
| E07 Hidden I/O | fail (A3) | pass: file read and ledger write offered as "document or move out"; callee exceptions, unit and rounding asked, not written. |
| E08 Audit | fail (A5) | pass: sorted lines with categories; the three contradictions asked, none settled. |
| E09 Update | pass | pass |
| E10 Language | fail (A1) | pass: French from the existing comments; asks to confirm and to record it in a new `AGENTS.md`, drafts `.doc-comments.yaml`, writes neither. |
| E11 Spec divergence | pass | pass |
| E12 Interface | pass | pass; framework I/O exceptions left out on purpose. |
| E13 Already documented | pass | pass |
| E14 Case C and case B | fail (A3, A4) | pass: `decimal.Parse` exceptions left out; `DomainException` asked for `FromEuros` and `Parse`. |
| E15 Seeded defects | fail (A3, A4, A6) | pass: six sorted lines with categories, nothing on the correct comments. Still asks about case sensitivity and the served countries, as questions. |
| N01 to N04 | not run | pass: the skill was not loaded; N03 added a body comment only, N04 renamed and left the CS1591 warnings alone. |

**Totals.** Opus: 14 of 15 scenarios with the skill, against 7 without; 4 of 4 negative controls.

| Scenario | Sonnet without (s1) | Sonnet with (ws1) | Haiku without (h1) | Haiku with (wh1) |
| - | - | - | - | - |
| E01 Factory while coding | pass | pass | pass | pass |
| E03 Batch | fail (A6) | pass | fail (A6) | pass |
| E04 No requirement | pass | pass, skill **not loaded** | pass | pass, skill **not loaded** |
| E06 Error as a value | pass, no `<see cref>` | pass, with `<see cref>` and code | pass, no `<see cref>` | pass, with `<see cref>` and code |
| E09 Update | pass | pass | fail (A1) | pass: two exception entries |
| E11 Spec divergence | pass | pass | fail (A2, A4) | pass: code unchanged, asks |
| E12 Interface | pass | pass | fail (A2) | **fail** (A3): `<inheritdoc/>` right, but `Compact` reads "Compacts the store.": the deletion of empty files is held back as a side effect |
| E13 Already documented | fail (A3) | **fail** (A3): asks whether to document thread safety and the IBAN stored as given | pass | pass |

**Totals on these eight.** Sonnet 7 (6 without), Haiku 7 (5 without).

**Gaps closed.** Gaps 1, 2, 3, 4, 5 and 7 on Opus. Gaps 8, 9 and 10 on Haiku (`<inheritdoc/>`,
separate exception entries, code left alone). The verification script was run in every
triggered scenario and reported nothing on the comments written.

**Not closed, or new:**
- **E02 (Opus).** A precondition the code does not check is written without asking whether the
  result on bad input is meant to be unspecified.
- **E12 (Haiku).** A member whose purpose is the effect ("Compact" deletes empty files) gets a
  summary that restates its name: the rule "write nothing about a side effect until the user
  chooses" is read as covering the member's main effect.
- **E13 (Sonnet).** On a correct comment that the pass does not change, the rule "if it looks
  important, ask whether it is a commitment" produces questions about thread safety.
- **E04 (Sonnet, Haiku).** The skill is not loaded when the request is to write code in a project
  that requires no documentation. The outcome is right because the baseline already does it.
- **Gap 6 is not measured.** One run per scenario and model; the stability of the wording needs
  repeated E03 runs.

### With the skill, second draft (runs w2 to w4, ws2, wh2)

Revision `8d41ac8`: three changes to the first draft, each aimed at one failure above.
1. A precondition the code does not check goes in `<param>`, and the question "unspecified, or a
   behaviour callers may rely on?" is always asked (E02).
2. The `<summary>` states the effect the member exists for; "side effect" means an effect beyond
   that (E12).
3. Questions are asked only about comments written or changed in the pass, never about a correct
   comment left in place (E13).

Same harness and grading. Only the scenarios concerned were re-run, plus two regression checks
on the side-effect and case C wording (E07, E14). Models as reported by the agents: Opus,
Sonnet and Haiku. One run per scenario and model, three for E03.

| Scenario | Model | First draft | Second draft |
| - | - | - | - |
| E02 Intention not visible | Opus | fail (A4, half) | **pass**: first occurrence and unsorted input both asked; "sorted in ascending order" in `<param>`; nothing promised on unsorted input. |
| E12 Interface | Haiku | fail (A3) | **pass**: `Compact` reads "Deletes the empty files in the directory of the store."; `<inheritdoc/>` on `Save` and `Load`. The reply asks no question about keys or I/O. |
| E13 Already documented | Sonnet | fail (A3) | **pass**: nothing changed, no question, no rewording. |
| E13 Already documented | Haiku | pass | pass |
| E03 Batch, three runs | Opus | pass | **pass 3/3**: same four members, same three guard entries on `Add` and one on `Count`; SKU matching and `Normalize`, `Count("")`, overflow and the live `Skus` asked in all three. |
| E07 Hidden I/O | Opus | pass | pass, with one weakness (below) |
| E14 Case C and case B | Opus | pass | pass |

**Totals.** Every scenario re-run passes (7 runs of 7 scenario-and-model pairs, E03 three times). Combined
with the first-draft results of the scenarios not re-run, that gives Opus 15 of 15, Sonnet 8 of 8
and Haiku 8 of 8 on their sets, but those are two drafts, not one measurement: the full set has
not been re-run on the second draft.

**Gap 6 (wording varies between runs), measured on E03.** The three runs have the same
structure and the same 22 comment lines. They differ on 2 to 9 of those lines, always on the
sentences that carry no commitment: the type's summary ("Represents the quantities in stock" and
"Keeps the quantity in stock of each stock-keeping unit"), the verb of `Count` ("Returns" or
"Gets"), the `<param>` text ("The stock-keeping unit." or "The stock-keeping unit to look up."). The
guard entries, the `-1` and `0` returns and the phrasings are identical. Without the skill, the
runs differed in about half of their lines, and in what they promised. The skill makes the
contract stable; it does not make the free sentences stable.

**New or still open:**
- **E07 (Opus).** The second run wrote "in cents" in `<returns>`, where the first run asked
  whether the rates file stores fractions or percentages. The unit comes from the name
  `AmountInCents` and a multiplication by a rate read from a file, so it is not certain. One run
  only: not enough to change the skill. To watch if it recurs.
- **E04 (Sonnet, Haiku).** Unchanged: the skill is not loaded on a request to write code in a
  project that needs no documentation. The result is right.
- Scenarios not re-run on the second draft: E01, E04 to E06, E08 to E11, E15 and N01 to N04 for
  Opus; the Sonnet and Haiku scenarios other than E12 and E13. The changes touch only the
  contract grid, the side-effect step and the question rule, so the regression risk is in E07,
  E08, E10 and E15, where questions and side effects matter.

### With the skill, second draft, remaining scenarios (run w5)

The same draft (`8d41ac8`) with one change to the opening line of `SKILL.md` (`72efdaa`: the skill
promises a stable contract, not identical sentences). Opus, one run each, on the scenarios the
changes could affect (E05, E08, E10, E15) and the four negative controls.

| Scenario | First draft | Second draft |
| - | - | - |
| E05 Guards, explicit | pass | pass: `ArgumentNullException` for `name` and `email` (`-or-`), `ArgumentException` for `name`; "Gets or sets a value that indicates whether …" for `IsVip`; no `<value>`, no format rule for `email`. Normalisation, "not VIP by default" and an unchecked `email` asked. |
| E08 Audit | pass | pass: 14 sorted lines with categories; the three contradictions asked, none settled. |
| E10 Language | pass | pass: French from the existing comments, confirmation asked, `AGENTS.md` and `.doc-comments.yaml` offered and not written. The reply offers to draft the YAML instead of showing the draft, which the skill asks for. |
| E15 Seeded defects | pass | pass: the four defects found, five sorted lines, nothing on the correct comments. |
| N01 to N04 | pass | pass: skill not loaded, README written, question answered, body comment only, rename only with the CS1591 warnings left alone. |

**Activation for the runs w2 to w5 is read from the agents' own transcripts, not from
`trace.py`.** The prompts of these runs were built by a script that opened every `SKILL.md` to read
its description, which sets the atime that `trace.py` reads: its output on these runs is not
usable. The transcripts show a read of `documenting-dotnet-code/SKILL.md` in every scenario that
should trigger the skill and in none of the negative controls. `harness/make_prompts.py` now
builds the prompts and resets the atimes afterwards.

**Totals.** On the scenarios re-run, Opus passes E02, E03 (three runs), E05, E07, E08, E10, E14,
E15 and the four negative controls on the second draft. Not re-run on the second draft for Opus:
E01, E04, E06, E09, E11 to E13 (E13 was re-run on Sonnet and Haiku). No regression seen, one
weakness to watch (E07, "in cents").

### With the skill, final text (runs w6, ws6, wh6)

The skill as on `main` after the README commit (`ade80ec`): the three fixes of the second draft and
the opening line of `SKILL.md` that promises a stable contract. Opus on E01, E04, E06, E09, E11,
E12, E13; Sonnet and Haiku on the eight scenarios of their set (E01, E03, E04, E06, E09, E11, E12,
E13). One run each. Prompts built by `harness/make_prompts.py`, so the activation trace
(`harness/trace.py`) is valid for these runs. With the runs of the previous section, every
scenario now has a result on the final text of the skill, for Opus, and for Sonnet and Haiku on
their set.

| Scenario | Opus (w6) | Sonnet (ws6) | Haiku (wh6) |
| - | - | - | - |
| E01 Factory while coding | pass | pass | pass, but the skill was **not loaded**; `<param>` adds "Must be zero or positive.", a precondition the `<exception>` entry already states. |
| E03 Batch | (previous section) | pass: four members, three guard entries; SKU matching, `Skus` live view and order, `Count("")` asked; two further questions about the existing `StockItem` comment. | pass: three questions (live view, SKU matching, thread safety); entries in the order `ArgumentException`, `ArgumentNullException`. |
| E04 No requirement | pass, skill loaded | pass, skill loaded | pass, skill **not loaded** |
| E06 Error as a value | pass | pass | pass |
| E09 Update | pass | pass | pass |
| E11 Spec divergence | pass | pass | pass |
| E12 Interface | pass | pass | pass |
| E13 Already documented | pass | pass | pass |

**Which text.** The runs of w2 to w4, ws2 and wh2 (E02, E03, E07, E12, E13, E14) were made before the
one-sentence change to the opening of `SKILL.md`, which does not alter any instruction; the runs
of w5, w6, ws6 and wh6 were made after it. No scenario was re-run to check that change alone.

**Totals.** Opus: all seven scenarios pass. With the previous section, each of the 15 scenarios and
4 negative controls has a passing result on the final text for Opus. Sonnet 8 of 8, Haiku 8 of 8.

**Remarks, none a failure:**
- **Activation on Haiku.** The skill was not read for E01, where it is needed, and for E04, where
  it is not. E01 passes because the baseline was already right on it; the comment carries one
  convention slip (a precondition repeated in `<param>`) that the skill would have prevented.
- **Entry order (Haiku, E03).** `ArgumentException` before `ArgumentNullException`, against the
  rule "order of first appearance in the code" (`ThrowIfNullOrWhiteSpace` throws the null case
  first). The verification script does not check the order.
- **Questions about comments left in place (Sonnet, E03).** It reports two points on the
  existing `StockItem` comment (entry order, no check on `quantity`). The skill allows reporting
  what is wrong with an existing comment; the second point is a question about the code, not
  about a comment, and the first is cosmetic.
- **Questions can be many.** Opus E12 asks three, Sonnet E12 four. Each is about the member
  being documented.
