# Writing for more capable models

Source: OpenAI, "Rethinking skills and prompts for GPT-6 Astra"
(<https://developers.openai.com/blog/rethinking-skills-and-prompts-for-gpt-6-astra>), read in
full on 2026-11-26. Notes are paraphrased. The article is about OpenAI models; Anthropic's own
advice (test on each target model) means these points are hypotheses to test, not rules.

## Contents
- Principles
- How to audit a skill

## Principles
- Keep descriptions short: long ones are truncated when many skills are installed. Keep what
  says when to use the skill, narrowly enough that it does not load for loosely related tasks.
- Remove contradictory or overstated triggers.
- Keep `SKILL.md` a small router to documents and scripts read only when needed.
- Cut detailed step-by-step recipes: capable models handle nuance, and a rigid itinerary can
  hurt the result.
- Define the goal, the full scope (do, run, inspect, fix) and what "done" means. Without a
  finish line a model may stop at a first draft.
- Soften "ask first" boundaries and constraints written for weaker models; they can make a
  careful model stop too early. Keep a constraint only when it prevents a real problem.
- A skill may be read by agents on other models, so check that guidance for one does not
  over-constrain another.

## How to audit a skill
For each instruction ask: is it still needed, does a model do it unprompted, does it serve a
real failure seen in evals? Keep the rules that protect an invariant (nothing invented, nothing
destructive) and the rules an eval showed to be necessary; cut the rest. The article gives no
method to measure the effect of a revision, so use the evals.
