# Existing skill-writing skills

Read on 2026-11-26. Confidence differs, and the notes say which.

## Contents
- Anthropic `skill-creator`
- Matt Pocock `write-a-skill`
- What this skill does differently

## Anthropic `skill-creator`
Source: <https://github.com/anthropics/skills/blob/main/skills/skill-creator/SKILL.md>. Confidence:
the file was summarised by a reading tool, not read line by line.
- Loop: interview about intent, draft, write two or three realistic test prompts, run each with
  the skill and as a baseline (no skill for a new skill, the old version for an existing one),
  let the user review, revise, repeat, then enlarge the set.
- Assertions are added while runs are in progress and must be objectively checkable; subjective
  qualities stay with human review.
- Description tuning: about 20 queries, half that should trigger and half that should not (near
  misses, not obvious non-matches), split into training and held-out sets, a few optimisation
  rounds, choose by held-out score. Descriptions are written somewhat insistently because models
  under-trigger; one-step requests may never trigger a skill.
- Style: explain the reason behind an instruction rather than shouting ALWAYS or NEVER; stay lean;
  generalise from examples; read the transcripts, not only the outputs.
- It relies on bundled scripts and sub-agent instruction files (grader, comparator, analyzer) and
  a review viewer. The summary found nothing about README files.

## Matt Pocock `write-a-skill`
Source: <https://skills.sh/mattpocock/skills/write-a-skill>. Confidence: lower; only a summary
of a listing page could be read, the file itself was not reachable.
- Four steps: gather requirements, draft, review with the user, finalise.
- A short `SKILL.md` (quick start, workflows, advanced features) with longer material moved to
  separate files, and scripts for deterministic operations.
- The description is written for the agent, with trigger keywords.

## What this skill does differently
It adds the repository's own rules (see `SKILL.md`) and a script that checks the mechanical
rules, so a model does not have to remember them. It does not duplicate the optimisation
tooling of `skill-creator`; use that tool when a description needs systematic tuning.
