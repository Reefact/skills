# authoring-decision-records

A skill that helps think through, write, review and replace **Important Decision Records**
(IDR, also called ADR; `DEC` is the default identifier prefix, as in `DEC0042`): durable documents that explain why a decision was taken, so that
a reader years later understands it without having been there.

> The instructions the agent actually follows are in [`SKILL.md`](SKILL.md), which is the source
> of truth. This file is documentation for people.

## Purpose

It is a process more than a template. It helps the user *think* before writing, then writes a
record that holds only what the user provided or validated, and leaves the decisions to the
human.

## Features

- **Exchange / challenge.** The default mode. The agent separates facts from arguments, spots
  inconsistencies and blind spots, proposes credible alternatives (the status quo included) and
  explores consequences and risks. It does not turn the target format into a questionnaire, and a
  confirmed arbitration is not reopened after its consequences are presented and confirmed.
- **Writing**, only on explicit request. It uses what was validated, in a strict format: status
  history, Context (facts), Decision (one sentence), Rationale (arguments), Alternatives
  considered, Consequences (Positive, Negative, Risks). Implementation plans belong elsewhere.
  The bundled English and French templates fix the headings in each language; status labels follow the language glossary (with optional repository overrides).
- **Review**, read-only. A coherence review judges the record on what was known on its date; a
  reassessment asks whether the decision still holds today.
- **Superseding.** A decision that changes becomes a new record. The old one is never rewritten.
- **Independent cold read** of every record, through
  [`cold-read-document`](../cold-read-document/).
- **Multilingual records and indexes**, one canonical source followed by faithful translations; one index per language and the same semantic status history.
- **Per-repository conventions** in a small `.decision-records.yaml`.

### What never bends

- The agent **invents nothing**. Facts come from the user: a Rationale that rests on a Context the
  agent made up is not valid, however coherent it looks.
- An **accepted record's content is never rewritten**; only status rows can be added.
- The agent **never decides** that a record is accepted, rejected, deprecated or superseded. It
  applies a transition when the user explicitly asks for it.

### Modes and the path of a record

```mermaid
flowchart TD
    U["User message"] --> M{"What is asked?"}
    M -->|"Thinking about a decision"| X["Exchange / challenge"]
    M -->|"Explicit request to write"| W["Writing"]
    M -->|"Review an existing record"| R["Review (read-only)"]
    X -->|"Explicit request to write"| W
    W -->|"Something is missing and blocks"| X
    W --> C["Final coherence check"]
    C --> CR["Cold read in a fresh sub-agent"]
    CR --> K["Apply the findings"]
    K -->|"A finding needs missing information"| Q["Ask the user"]
    Q --> K
    K --> D["Record delivered"]
```

### Status lifecycle

The record keeps the history of the *decision*. Git keeps the history of the *document*. Each
status is a new row, dated the day that state was reached; the content of an accepted record is
never rewritten. When the user confirms a decision was accepted but nobody knows when, the date is
written using the glossary's unknown-date label; a date is never invented.

```mermaid
stateDiagram-v2
    state "Superseded by a new record" as Superseded
    [*] --> Proposed: proposed now (dated today)
    [*] --> Accepted: already accepted, date given by the user (or Unknown)
    Proposed --> Accepted: the user accepts
    Proposed --> Rejected: the user rejects
    Accepted --> Deprecated: the user authorises
    Accepted --> Superseded: the replacing record is accepted
```

### Cold read

```mermaid
sequenceDiagram
    participant U as User
    participant W as Writer agent
    participant R as Cold reader (fresh sub-agent)
    U->>W: Write the record
    W->>W: Draft and final coherence check
    W->>R: Canonical record and index only
    R-->>W: Findings (remove, explain, rephrase, mismatch)
    W->>U: Question, if a finding needs information not yet validated
    W->>W: Apply the findings
    W->>U: Validate canonical content
    W->>W: Derive translations and language indexes
    W->>R: Canonical and translated files for fidelity review
    R-->>W: Translation findings
    W->>U: Record and what changed
```

### Configuration

Conventions live in the repository, not in the skill. They are read only when needed and created
at the first write.

```mermaid
flowchart TD
    S["A record is about to be written"] --> E{".decision-records.yaml exists?"}
    E -->|"Yes"| V{"All keys valid?"}
    V -->|"Yes"| G["Use it, ask nothing"]
    V -->|"A key is missing"| K["Ask for that key only, then write it back"]
    E -->|"No"| P["Look at what the repository already holds"]
    P --> Q["Propose each value, ask to confirm"]
    Q --> Y["Create .decision-records.yaml"]
```

| Key | Default | Meaning |
| - | - | - |
| `label` | `IDR` | What a record is called (IDR, ADR...) |
| `id_prefix` | `DEC` | Identifier prefix, followed by four digits |
| `directory` | `docs/decisions` | Where records live |
| `file_name` | `{id}-{kebab-case-title}.md` | File naming; must contain `{language}` with several languages |
| `index_file` | `docs/decisions/README.md` | Index of all records; use `{language}` for separate language indexes; empty means no index |
| `template_file` | empty | A repository template; empty means the bundled language template |
| `languages` | `[en]` | First language is canonical; others are translations |
| `glossary_files` | `{}` | Optional language-to-file mapping for repository glossary overrides |
| `eligibility` | `default` | `default`, `none` (no judgement: it writes what is asked), or your own rule (one or two sentences of free text in the YAML) |

By default, a decision earns a record only if it is **hard to reverse** and admits **more than one
reasonable answer**.

## Prerequisites

- **None to think and draft.** Without a repository, the record is given in the reply.
- To **write files**, the agent needs write access to the repository.
- For the **independent cold read**, the environment must be able to start a fresh sub-agent that
  can use [`cold-read-document`](../cold-read-document/). Otherwise the skill falls back to a
  self-check and says so.

## Examples of use

Thinking:

> I'm wondering whether to replace Kafka with RabbitMQ for notifications. Challenge me before I
> decide to record anything.

Writing, once the exchange is done:

> Write the IDR.

Documenting a decision already taken:

> Document our decision to use structured JSON logs. It was accepted on 12 March 2026. Reason:
> our log aggregator only indexes JSON.

Reviewing:

> Do a coherence review of DEC0042. We have no access to the original discussions.

Replacing:

> DEC0042 no longer holds. We now use RabbitMQ because we already operate it. Write the
> replacement.

> I accept DEC0043. It replaces DEC0042.

## Interactions with other skills

- [`cold-read-document`](../cold-read-document/) reads each finished record as a stranger and
  returns findings (`remove`, `explain`, `rephrase`, `mismatch`) that the writer applies. It is an
  optional collaboration: the skill works without it, with a weaker fallback.
- The skill never commits, pushes or opens a pull request unless asked.

## Known limitations

- **The cold read depends on sub-agents.** Without them the fallback is a self-check by an agent
  that cannot forget the conversation.
- **Identifier collisions between branches are not prevented.** The next number is the highest
  present plus one, so two branches can pick the same one. Check uniqueness in CI.
- **No deterministic validation.** Statuses, indexes and identifiers are checked by the agent, not
  by a script.
- **A multi-file change is verified, not transactional.** The agent checks every file can be
  written before applying, but a failure midway can still leave a partial state, which it reports.
- **Behaviour is probabilistic.** The evals in [`evals/authoring-decision-records/`](../evals/authoring-decision-records/README.md) describe the expected
  behaviour and are meant to be run by hand; this candidate revision has not yet been behaviourally qualified.
- Provenance cannot be verified without the original sources. When reviewing an older record whose
  sources are unavailable, the skill reports claims it cannot check as unverifiable, not as
  invented.
