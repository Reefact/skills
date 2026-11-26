# Testing a skill with evals

Sources: OpenAI, "Testing Agent Skills Systematically with Evals"
(<https://developers.openai.com/blog/eval-skills>) and Anthropic's best practices, both read in
full on 2026-11-26. `prior-art.md` adds the `skill-creator` method. Notes are paraphrased.

## Contents
- What to measure
- Building the prompt set
- Graders
- Loop and pitfalls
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

## Applying it here
- Always run the baseline (no skill) as well; a skill that changes nothing is not worth keeping.
- A scenario that passes once says little: rerun the ones that matter and the ones that failed.
  A run that depends on a model's mood is a defect of the skill's wording, as the unstable
  "write the record from a decision alone" case showed.
- Keep negative controls from the first version.
- State the model used in every result.
