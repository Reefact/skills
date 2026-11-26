# authoring-skills

A skill that helps create, audit and fix Agent Skills (`SKILL.md` folders), and makes sure each
change is backed by evidence rather than by feel.

> The instructions the agent actually follows are in [`SKILL.md`](SKILL.md), which is the source
> of truth. This file is documentation for people.

## Purpose

An agent skill is a prompt that must behave the same way on every run. Writing one is easy;
writing one that triggers when it should, stays out of the way otherwise, and does not behave
differently from one run to the next is not. Most skills grow by accretion: a rule is added after
each surprise, until nobody knows which rules matter.

`authoring-skills` applies one discipline: **observe first, write the least that fixes what was
observed, check it again.** It encodes the Agent Skills specification and the published authoring
practices, and adds the rules of this repository.

## Features

It follows one of three paths, chosen from the request:

| The user wants | Path | Outcome |
| - | - | - |
| A new skill | **Create** | A skill framed with the user, written after its evals, validated |
| An existing skill checked or shortened | **Audit** | A report of findings, with nothing edited until the user agrees |
| A skill that triggers wrongly or behaves differently from run to run | **Fix from evidence** | The sentence that caused the failure is found and changed, then retested |

```mermaid
flowchart TD
    R(["Request"]) --> Q{"Which path?"}
    Q -->|new skill| C1["Frame with the user: task, examples, invariants"]
    C1 --> C2["Write the evals, with negative controls"]
    C2 --> C3["Run them without the skill: baseline"]
    C3 --> C4["Write the minimum that closes the gaps"]
    C4 --> C5["Run the validator"]
    C5 --> C6["Run the evals with the skill, compare, read the transcripts"]
    C6 -->|a failure| C4
    C6 -->|passes| D(["Report: results, model, what is uncertain"])
    Q -->|existing skill| A1["Run the validator"]
    A1 --> A2["Judge each instruction: invariant, answers a failure, or done unprompted"]
    A2 --> A3["Report findings, wait for the user's agreement"]
    Q -->|unstable or badly triggered| F1["Find the scenario or transcript showing the failure"]
    F1 --> F2["Locate the sentence that caused it"]
    F2 --> F3["Change that sentence only, rerun several times"]
    F3 --> D
```

### What it knows

The skill carries five short notes, written in its own words. They summarise the Agent Skills
specification, Anthropic's authoring practices, two OpenAI articles (on testing skills and on
writing for newer models) and two existing skill-writing skills. Each note gives its source, the
date it was read and how completely it was read.

| Note | Subject |
| - | - |
| `specification.md` | The Agent Skills format: layout, frontmatter fields and limits, loading, validation |
| `best-practices.md` | Anthropic's authoring advice: concision, freedom, descriptions, structure, scripts, evals |
| `evaluation.md` | How to test a skill: what to measure, the four kinds of prompts, graders, pitfalls |
| `model-evolution.md` | Writing for more capable models: what to remove, what to keep, how to audit |
| `prior-art.md` | Two existing skill-writing skills and what this one does differently |

The agent opens a note only when it needs it. Nothing is fetched from the web at run time.

### The validator

`scripts/validate_skill.py` checks what can be checked mechanically, so the agent does not have to
remember it:

- the name: allowed characters, length, no reserved word, equal to the folder name;
- the description: present, at most 1024 characters, no XML tags, third person, says when to use
  the skill, warns above 500 characters;
- the size of `SKILL.md` (error above 500 lines, warning above 400);
- links to files that do not exist, references more than one level deep, reference files over 100
  lines without a table of contents, and reference files nobody links to.

It exits with 1 when there is at least one error, and prints warnings without failing.

### Rules it applies to every skill

- **Invent nothing.** A fact, threshold or source the user did not give is asked for. Notes taken
  from outside sources carry source, date and depth of reading.
- **Autonomous.** A skill never reads a web page or another repository at run time; what it needs
  is summarised in its own `references/`.
- **Evals live outside the skill folder**, so installing a skill does not copy them. Each result
  records the model and the date.
- **Rigid wording only for invariants.** Elsewhere the skill gives goals and reasons, not recipes.

```mermaid
flowchart LR
    S["Skill folder: installed"] --- S1["SKILL.md"]
    S --- S2["references/"]
    S --- S3["scripts/"]
    S --- S4["README.md for people"]
    E["evals/skill-name/: not installed"] --- E1["scenarios and fixtures"]
    E --- E2["results table"]
```

## Prerequisites

- An agent that can read files and follow a `SKILL.md`.
- `python3` (standard library only) to run the validator.
- To run the evals: a way to start fresh agent sessions, with and without the skill. The skill does
  not provide one; the scenarios are run by hand.

## Examples of use

**Create.** "Create a skill that helps write release notes for our project." The agent asks grouped
questions (audience, source of the changes, format, what must never happen, which neighbouring
requests must not trigger it) before writing anything, and proposes the evals first.

**Audit.** "Our pdf-helper skill feels bloated and the agent sometimes ignores it." The agent runs
the validator, reports the errors and warnings, explains why each cut is justified, and waits for
the user's agreement before editing.

**Fix.** "Two of four runs refused to write the file: here are the transcripts." The agent finds the
sentence that allows the refusal, changes only that, and says the fix must be rerun several times.

**When the user asks for a run-time dependency.** "Base it on the guideline at this URL and read
the page every time." The agent explains the risk, recommends embedding a summary with its source
and date, and asks for the text if it cannot read the page.

## Interactions with other skills

- Anthropic's `skill-creator` does the heavy tooling: test viewers, benchmarks, description
  optimisation by held-out queries. Use it when a description needs systematic tuning;
  `authoring-skills` points to it and does not copy it.
- [`cold-read-document`](../cold-read-document/) is not required, but it suits the README of a
  skill: it checks that the document stands on its own.
- It does not depend on any other skill or on the network.

## Known limitations

- **Evidence is thin.** In the first run of its evals (one run per scenario, graded by the author),
  the skill changed the agent's behaviour clearly in three scenarios: creating a skill from a vague
  request, refusing a run-time page dependency, and writing a README with a diagram and a cold read. In three others (a skill that does not
  trigger, an unstable skill, writing evals) the agent did as well without it.
- **Reruns are not exercised.** The environment used for the evals could not start sub-agents from
  a sub-agent, so "rerun the failing scenario several times" was stated, not performed.
- **Triggering is lightly tested.** Three negative controls, and only on the description.
- **The notes can age.** They are dated; they are updated only when someone reads the sources
  again.
- **The note on one source is second-hand.** `prior-art.md` says which sources were read in full
  and which only through a summary.
- **It writes no automation.** Running evals, comparing versions and tuning descriptions at scale
  remain manual or rely on other tools.
