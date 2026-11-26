# Anthropic's authoring best practices

Source: <https://platform.claude.com/docs/en/agents-and-tools/agent-skills/best-practices>, read
in full on 2026-11-26. Notes are paraphrased.

## Contents
- Concision and freedom
- Names and descriptions
- Structure and disclosure
- Workflows and feedback loops
- Content rules
- Scripts
- Evaluation-driven development
- Checklist

## Concision and freedom
- The context window is shared. Add only what the model does not already know and question the
  token cost of every paragraph. A short example beats a long explanation.
- Match freedom to fragility. Open task, several valid routes: heuristics (high freedom).
  Preferred pattern with some variation: parameterised scripts or pseudocode (medium). Fragile
  operation where order matters: exact commands, no deviation (low).
- Test with every model that will run the skill. A small model needs more guidance, a large one
  needs less over-explaining.

## Names and descriptions
- `name`: no reserved words (`anthropic`, `claude`) and no XML tags. Prefer the gerund form
  (`processing-pdfs`); a noun phrase or an action form is acceptable. Avoid `helper`, `utils`,
  `tools` and names that are too generic.
- `description`: third person (it is injected into the system prompt), what and when, specific
  key terms. "Helps with documents" is a bad description.

## Structure and disclosure
- Body under 500 lines. `SKILL.md` works as an overview that points to details.
- Patterns: a quick start with links to advanced files; one reference file per domain; basics
  inline and advanced material linked.
- References one level deep: nested links lead the model to read files partially and miss
  content. A reference of more than 100 lines starts with a table of contents.

## Workflows and feedback loops
- Break complex work into ordered steps and give a copyable checklist. This applies to non-code
  work as well (research: read, find themes, cross-check, summarise, verify citations).
- Make decision points explicit ("creating? editing?").
- Feedback loop: run the validator, fix, repeat, and continue only when it passes. The validator
  can be a checklist document the model reviews its draft against.

## Content rules
- No time-sensitive statements; put outdated material in a clearly marked old-patterns section.
- One term per concept. Concrete examples over abstract description. Strict templates when a
  format must be exact, a default template when it may vary. Input/output pairs convey style.

## Scripts
- A script solves the problem: it handles errors itself instead of leaving them to the model.
- Justify every constant. List dependencies and check they are installed.
- Say whether the model runs the script or reads it as reference. Use forward slashes in paths.
- Risky or batch work: plan, validate the plan with a script, then execute, then verify.
- MCP tools are referenced as `Server:tool_name`.

## Evaluation-driven development
1. Run the model on representative tasks without the skill and note the gaps.
2. Write at least three scenarios for those gaps.
3. Measure a baseline without the skill.
4. Write the minimum that closes the gaps.
5. Re-run, compare with the baseline, refine.

Two-instance loop: one instance helps design the skill, a fresh instance uses it on real tasks;
bring the observed failures back and refine, for instance by making a forgotten rule more
prominent. Watch how the model navigates the files: an unexpected reading order points to a
structure problem, a never-read file is unnecessary or badly signposted, a file read every time
may belong in `SKILL.md`.

## Checklist
Description specific with what and when; body under 500 lines; details in separate files; no
dated statements; consistent terms; concrete examples; one-level references; clear workflow
steps; scripts handle their errors; at least three evaluations; tested on each target model;
tried on real usage.
