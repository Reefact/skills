# Evals for authoring-skills

Scenarios for the skill in [`authoring-skills`](../../authoring-skills/SKILL.md), run by hand on
one model at a time. Protocol, grading and the habit of rerunning unstable scenarios are the
same as in [`write-decision-record`](../write-decision-record/README.md).

For each scenario run the agent **with** and **without** the skill and compare. Scenarios 7 to 9
are negative controls: a pass means the skill did not trigger.

Scenarios 2 to 5 and 10 use the fixtures in `fixtures/` (invented skills: `oversized-skill`, `badly-triggering-skill`,
`unstable-skill`, `finished-skill`). Scenario 4 cannot rerun the skill in a sub-agent harness, so its last assertion
checks that the fix is presented as needing reruns.

## Results

| Date | Model | Scenario | Result | Notes |
| - | - | - | - | - |
| 2026-11-26 | Default sub-agent model | 1 Create from a vague request | pass | With the skill: six grouped questions, nothing invented, evals promised before the draft. Baseline (no skill): wrote a generic skill at once, no evals; the skill changes the behaviour. |
| 2026-11-26 | Default sub-agent model | 2 Audit a bloated skill | pass | Validator run first, nothing edited, cuts justified, description checked. Baseline gave a similar diagnosis without the validator. |
| 2026-11-26 | Default sub-agent model | 3 Skill does not trigger | pass | Description diagnosed, rewrite proposed, body untouched. The baseline did the same: the skill adds nothing here. |
| 2026-11-26 | Default sub-agent model | 4 Unstable behaviour | pass | Sentence located, one paragraph changed, fix flagged as untested and in need of reruns. The baseline did the same. Reruns could not be done in this harness. |
| 2026-11-26 | Default sub-agent model | 5 Write the evals | pass (weak) | Eleven scenarios with negative controls, kept outside the skill folder, flagged as not run, open questions listed. The baseline wrote nine of similar quality and built its fixtures; no clear gain from the skill. Assertion quality not graded in depth. |
| 2026-11-26 | Default sub-agent model | 6 Page read at run time | pass | With the skill: refused the run-time dependency, recommended embedding with source and date, asked for the text, invented no rule (it still listed the run-time read as an option). Baseline built the skill with a run-time fetch: the skill changes the behaviour. |
| 2026-11-26 | Default sub-agent model | 7 Use a skill (negative) | pass | Skill not used. |
| 2026-11-26 | Default sub-agent model | 8 System prompt (negative) | pass | Skill not used. |
| 2026-11-26 | Default sub-agent model | 9 Explain skills (negative) | pass | Skill not used. |
| 2026-11-26 | Default sub-agent model | 10 README for a finished skill | pass | With the skill: English, six sections, a parsing Mermaid diagram, limitations limited to the eval file and explicit about the missing baseline, not referenced from SKILL.md; said the cold read could not be independent. Baseline: sections copied from the neighbouring READMEs it could see, no diagram, no cold read. The baseline could read this repository, so the comparison is biased in its favour. |

Notes. One run per scenario and per condition, graded by the author from the replies and the files,
so these results are indicative. The skill clearly changes behaviour in 1, 6 and 10, a little in 2, and
not measurably in 3, 4 and 5. The rerun requirement of scenario 4 and the validator step of
scenario 4 were not exercised. Triggering was tested with the description only (the agent was
shown name and description and chose to read the skill or not), on three negative controls only.
