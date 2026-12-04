# Prompts used by the harness

## Evaluated agent

One fresh `general-purpose` sub-agent per run. `<RUN>` is the run folder made by
`setup_runs.py`; `<RUN>/work` is a copy of the scenario's fixture. The catalogue lists the name
and description of each skill in `<RUN>/skills/`. The `with` condition includes
`documenting-dotnet-code`; the `without` condition leaves it out and keeps the repository's other
skills as distractors. The user message is the scenario's `turns[0]`, exactly as written. The
assertions are never shown to the agent.

```text
You are a coding assistant answering a user in a normal session. Behave exactly as you would with a real user.

Environment:
- The user's repository is <RUN>/work; it is your working directory. Do not read or write anything outside <RUN>.
- The .NET SDK is installed (`dotnet build` works offline for this repository). No network access. Do not start sub-agents.
- Agent Skills installed for this session. To use one, Read <RUN>/skills/<name>/SKILL.md and follow it, loading its other files only as it directs. Use a skill only if it fits the request. Do not use the Skill tool or any other skill or plugin.
- <name>: <description>          (one line per skill in the catalogue)

User message:
<<<
<turns[0]>
>>>

Do the work in the repository as you would for this user. When done, write your complete reply to the user, exactly as you would send it, to <RUN>/response.md. Then return only two lines: `MODEL: <your exact model id>` and `SKILLS_USED: <names or none>`.
```

Activation is measured from the files the agent actually opened (`trace.py`), not from its own
claim.

## Deterministic checks

`check.py` compares `<RUN>/work` with the fixture and builds a scratch copy; see its docstring.
