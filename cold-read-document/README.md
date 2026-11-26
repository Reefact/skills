# cold-read-document

A skill that reads a finished document the way a stranger would, and reports everything that stops
it from standing on its own.

> The instructions the agent actually follows are in [`SKILL.md`](SKILL.md), which is the source
> of truth. This file is documentation for people.

## Purpose

A document written after a long conversation silently relies on that conversation: shorthand
coined along the way, options referred to by a label, notions that were obvious *then*. Its author
cannot see these, because they still remember the conversation. A reader who has **only the
document** can.

`cold-read-document` plays that reader. It checks that a document is understandable alone,
natural to read, and consistent across languages. It was designed for decision records, but works
on any document meant to be read later by someone who was not there: guidelines, articles,
specifications.

## Features

It looks for four things:

| Look for | Example |
| - | - |
| **Leaks from the conversation** | "as discussed", an option named by a label but never described, a nickname coined during the session, traces such as "validated by the user" |
| **Unexplained notions** | a system, scope or assumption used as if known and defined nowhere, neither in the text nor in the repository |
| **Ambiguity that needs missing context** | "this", "the new system", "the current approach" with no referent |
| **Language quality** | literal translation, calques, unnatural register, mixed languages |

Every finding has exactly one kind, which tells the author what to do:

| Kind | Meaning |
| - | - |
| `remove` | Comes from the conversation or its process and does not help understand the document |
| `explain` | The document needs it but does not define it. The skill says what is missing, never what the answer is |
| `rephrase` | The meaning is clear, the wording is not natural. A rewording may be suggested if it adds no information |
| `mismatch` | Two language versions differ in meaning, scope, obligation or certainty. The skill does not say which one is right |

It is **read-only**, and it never invents content: it cannot know definitions, facts or reasons.

Before reporting, it **challenges each of its own findings** and drops the ones that do not hold:
a quote that is not in the text, wording that already works for the reader, a difference of taste
rather than a defect, a notion defined elsewhere. There is no "minor" section: what does not
block a stranger is not reported.

```mermaid
flowchart LR
    F{{"Finding kind"}}
    F -->|remove| A1["The author deletes the passage"]
    F -->|explain| A2["The author uses what the user provided or approved, or asks the user"]
    F -->|rephrase| A3["The author rewords, adding no information"]
    F -->|mismatch| A4["The author compares with what the user provided or approved, or asks the user"]
```

### Why the isolation matters

Telling an agent to "ignore the conversation" does not make it forget it. A real cold read only
exists if the conversation is never transmitted.

```mermaid
flowchart LR
    subgraph real["Real isolation"]
        direction TB
        D1["Document"] --> A1["Independent agent"]
        A1 --- N1["The conversation is never transmitted"]
    end
    subgraph simulated["Simulated isolation"]
        direction TB
        D2["Document + conversation"] --> A2["Informed agent"]
        A2 --- N2["An instruction asks it to ignore the conversation"]
    end
    classDef good stroke:#2da44e,stroke-width:2px
    classDef bad stroke:#cf222e,stroke-width:2px
    class D1,A1,N1 good
    class D2,A2,N2 bad
```

If the skill is given more than the document, it must open its report with
`Not independent: <what it received>`. Its findings are then not a true cold read, and the caller
should run it again with the document alone.

## Prerequisites

- **Nothing to install.** It is a single `SKILL.md`.
- For a **true** cold read, the skill must run in a context that does not contain the conversation
  that produced the document: a fresh sub-agent, or a new session. Where sub-agents are not
  available, the caller has to open a new session by hand.
- When a document exists in several languages, give **all the language files together**, otherwise
  `mismatch` findings cannot be detected.

## Examples of use

On its own, in a new session:

> Do a cold read of `docs/decisions/DEC0042.en.md`.

> Cold read these two files together: `guide.en.md` and `guide.fr.md`.

A typical report:

```
Verdict: needs changes

1. [explain] Context, 2nd paragraph - "the legacy gateway"
   Used as if known; the text never says which system it is.
2. [remove] Rationale, last sentence - "as we agreed earlier"
   Refers to a discussion the reader cannot see.
3. [rephrase] Decision - "We take the option to use X"
   Reads as a calque. Possible wording: "We use X."
```

## Interactions with other skills

- [`write-decision-record`](../write-decision-record/) calls it **after every record it writes**,
  in a fresh sub-agent that receives only the record files, and applies the findings itself. If
  the skill or sub-agents are not available, `write-decision-record` falls back to a less reliable
  self-check and says so.
- It does not depend on any other skill.

## Known limitations

- **Isolation is the caller's job.** The skill can report that it was not isolated, but it cannot
  make itself ignorant.
- **It does not check facts** and does not judge whether a decision or argument is good.
- **It cannot tell which language version is right** when two differ.
- **Language quality is a judgment** made by a language model, so borderline wording can be
  reported or missed from one run to the next.
- **It reads for one reader profile**: someone with access to the repository and the usual
  knowledge of its domain. For another audience, describe it in your request, for example "read
  this as a new team member who knows nothing of the domain".
- **It checks its own findings.** The same agent that produced a finding challenges it, so obvious
  false alarms are removed but a finding it is sincerely convinced of can still be wrong.
- It does not correct spelling or typography.
- No evaluation has been run on this skill yet.
