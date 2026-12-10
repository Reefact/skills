---
name: authoring-skills
description: Creates, reviews and improves Agent Skills (SKILL.md folders) against the Agent Skills specification and Anthropic's authoring practices, with evals written before the skill. Use when the user wants to create a skill, audit or shorten an existing one, fix a skill that triggers badly or behaves unstably, or write its evals.
---

# Authoring skills

A skill makes a stochastic agent behave predictably on one kind of task. Write the least text
that does so, and prove it with evals. Everything below serves that.

## Pick the path

| The user wants | Go to |
| - | - |
| A new skill | **Create** |
| An existing skill checked or shortened | **Audit** |
| A skill that triggers wrongly or behaves differently from run to run | **Fix from evidence** |

If the target skill, its audience or its expected behaviour is unclear, ask a few grouped
questions before writing. Do not guess what the user has not said.

## Create

1. **Frame.** Settle with the user: the task, two or three realistic requests, what a correct
   result looks like, what must never happen. Note invariants (nothing invented, nothing
   destructive) separately: they are the only parts that deserve rigid wording.
2. **Evals first.** Write at least three scenarios before the skill, plus negative controls
   (neighbouring requests that must not trigger it). Run them without the skill to get a baseline.
   See [references/evaluation.md](references/evaluation.md).
3. **Draft the minimum** that closes the gaps seen in the baseline. Router-style `SKILL.md`,
   detail in `references/`, deterministic work in `scripts/`. Match freedom to fragility: free
   text for judgement, exact steps only for fragile or irreversible operations.
   See [references/best-practices.md](references/best-practices.md).
4. **Validate** with `python3 scripts/validate_skill.py <skill-folder>` and fix every error.
   Rules: [references/specification.md](references/specification.md).
5. **Run the evals** with the skill, compare with the baseline, and read the transcripts, not
   only the results. Rerun failures and borderline passes: one run proves little. Follow the evidence protocol in
   [references/evaluation.md](references/evaluation.md); distinguish failures from checks not exercised.
6. **Iterate on evidence only.** Each change answers an observed failure; each failure becomes
   a permanent scenario.

## Audit

1. Run the validator. Report errors and warnings first.
2. For each instruction, ask whether it protects an invariant, answers a failure seen in evals,
   or is something the model does unprompted. Propose cutting the third kind, and say what is
   uncertain. See [references/model-evolution.md](references/model-evolution.md).
3. Check the description: third person, what and when, narrow, short. To tune triggering with
   a set of should/should-not queries, see [references/prior-art.md](references/prior-art.md).
4. Report findings; change nothing until the user agrees.

## Fix from evidence

Find the scenario or the transcript that shows the failure. Locate the sentence that caused it:
an ambiguous escape clause, an inference the skill never forbade, an instruction that conflicts
with another. Change that sentence, rerun the failing scenario several times, then the others.
Write down what the failure was and what the rerun showed. Verify fixtures and capture evidence
per turn; do not claim dependent-skill integration when only a fallback ran.

## Rules for every skill written here

- **Invent nothing.** A fact, a threshold or a source the user did not give is asked for, not
  made up. Notes taken from outside sources carry the source, the reading date and how fully
  it was read.
- **Autonomous.** A skill never depends on a web page or another repository at run time.
  Material it needs is summarised in its own `references/`. If it relies on another skill, its
  README says so.
- **Description.** Third person, says what and when, no vague words, no hype, no XML tags.
- **Size.** `SKILL.md` stays far under 500 lines; a reference over 100 lines starts with a
  table of contents; references stay one level deep and are linked from `SKILL.md`.
- **Vocabulary.** One term per concept, concrete examples, reasons given instead of capital
  letters.
- **Evals live outside the skill folder** so that installing the skill does not copy them. Record
  the model and the date with every result.
- **A user README documents the skill for people** and is never referenced by `SKILL.md`. Write
  it after the evals pass, in English, with these sections: purpose, features, prerequisites,
  examples of use, interactions with other skills, known limitations. Add Mermaid diagrams where a
  picture explains a path, a lifecycle or an isolation better than prose, and check that they
  parse. The limitations state the real eval evidence, including where the skill made no
  difference. Then run the cold read below on it.
- **Cold read of the README.** If `cold-read-document` is available, start a fresh sub-agent that
  receives only the README (copy it alone to a scratch folder) and that skill, and apply its
  findings with what the user provided. If no sub-agent can be started, say the check was not
  independent.
- Follow the repository's own `CLAUDE.md` for layout and commits when it exists.

## When finished

Tell the user what was created, the eval results with the model used, what remains uncertain,
and one next step. Do not recap the steps.
