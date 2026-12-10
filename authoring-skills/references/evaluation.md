# Testing a skill with evals

Sources: OpenAI, "Testing Agent Skills Systematically with Evals"
(<https://developers.openai.com/blog/eval-skills>) and Anthropic's best practices, both read in
full on 2026-11-26. `prior-art.md` adds the `skill-creator` method. Notes are paraphrased.

## Contents
- What to measure
- Building the prompt set
- Graders
- Loop and pitfalls
- Run evidence protocol
- Applying it here

## What to measure
Four families, kept to a short must-pass list:
- **Outcome:** did the task end and does the result work?
- **Process:** was the skill invoked, were the expected steps and tools used?
- **Style:** does the output follow the conventions the skill sets?
- **Efficiency:** no thrashing, no useless commands, reasonable token use.

## Building the prompt set
About 10 to 20 prompts for one skill, each with an identifier, a flag saying whether the skill
should trigger, and the text. Mix four kinds:
- explicit (names the skill);
- implicit (describes the situation without the name; this tests name and description);
- contextual (noise around the same need);
- negative controls (a neighbouring request that must not trigger the skill).

Every manual fix or observed failure becomes a new row.

## Graders
- **Deterministic**, on the trace or the files: a command ran, a file exists, how many commands
  ran and in what order, token use, a clean repository. Cheap and explainable.
- **Model-graded**, for what cannot be checked mechanically: a second, read-only agent grades the
  result and answers in a fixed structure (overall pass, score, one entry per check with
  identifier, pass flag and note), so runs can be compared.
- Slow checks (build, smoke test) only when they remove a real risk.

## Loop and pitfalls
Define success in measurable terms, write the skill, run it by hand to find hidden assumptions,
turn each failure into a test, add deterministic then rubric checks, re-run after each change
and compare with the baseline.

Pitfalls: vague or overlapping names and descriptions (missed or false triggers); assumptions
about the environment (an empty folder, a package manager); steps skipped or reordered;
leftover state between runs, so start each run clean; judging only the final output, which hides
process failures; one pass/fail verdict, which hides what regressed.

## Run evidence protocol

- Before a run, verify each fixture contains the required files and initial state; use a fresh
  isolated copy per scenario. Missing preconditions are a test defect, not proof of behaviour.
- For multi-turn scenarios, capture the initial state and a reproducible file snapshot or diff
  after every turn, with untracked files included. Keep the prompt, reply and tool trace.
  Grade intermediate-state assertions against those snapshots, not the agent's own claims.
- Grade each assertion separately: **pass**, **fail**, or **not evaluated** (missing evidence,
  environment limitation, missing turn or unexercised path). Record the evidence and reason.
  A scenario passes only when all required assertions pass; any failure fails it, otherwise
  missing required evidence makes it incomplete. Report counts separately; never count an
  incomplete check or scenario as passing. An optional assertion is reported separately.
- Preserve every attempt and rerun, including failures. Record the model, date, exact evaluated
  revision, fixture, invocation method and limitations. Where possible, use an independent
  read-only grader; report if the orchestrator grades its own run.
- For a skill dependency, design separate integration and fallback scenarios. Verify actual
  invocation and independence in the trace, not just the agent's claim. Use a harness capable
  of launching the required agents; if unavailable, mark the integration check not evaluated.
- Follow the repository's rules for run isolation, storage and publication. Keep raw evidence
  apart from the validated scenarios and curated summaries; do not merge or publish raw
  results by default.

## Applying it here
- Always run the baseline (no skill) as well; a skill that changes nothing is not worth keeping.
- A scenario that passes once says little: rerun the ones that matter and the ones that failed.
  A run that depends on a model's mood is a defect of the skill's wording, as the unstable
  "write the record from a decision alone" case showed.
- Keep negative controls from the first version.
- State the model used in every result.
