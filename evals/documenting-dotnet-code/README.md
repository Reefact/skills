# Evals for documenting-dotnet-code

Scenarios for the skill `documenting-dotnet-code`, written before the skill as `authoring-skills`
requires. The framing they test is in [`framing.md`](framing.md); the sources behind it are in
[`sources.md`](sources.md). The scenarios and their assertions are in [`evals.json`](evals.json).

E01 to E12 must trigger the skill. N01 to N04 are negative controls: a pass means the skill was not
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

## Results

### Baseline, without the skill (runs b1 to b3)

To be filled in once the runs are graded.
