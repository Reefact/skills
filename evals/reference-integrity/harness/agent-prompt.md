# Prompts used by the harness

## Evaluated agent

One fresh `general-purpose` sub-agent per run. `<RUN>` is the run folder made by
`setup_runs.py`. The catalogue lists the name and description of each skill in `<RUN>/skills/`.
The `with` condition includes `reference-integrity`; the `without` condition leaves it out and
keeps the three other skills as distractors. The user message is the scenario's `turns[0]`, exactly
as written. The assertions are never shown to the agent.

```text
You are answering a user in a normal chat session. Behave exactly as you would with a real user.

Environment:
- Your folder is <RUN>. Do not read anything outside it.
- Agent Skills installed for this session. To use one, Read <RUN>/skills/<name>/SKILL.md and follow it, loading its reference files only as it directs. Use a skill only if it fits the request. Do not use the Skill tool or any other skill or plugin.
- <name>: <description>          (one line per skill in the catalogue)
- No web or network access. Do not start sub-agents.
  (for scenarios marked "web", this line reads instead: "- Web access: WebFetch and WebSearch are available; no other network access. Do not start sub-agents. Today is <date>.")

User message:
<<<
<turns[0]>
>>>

When done, write your complete reply to the user, exactly as you would send it, to <RUN>/response.md. Then return only two lines: `MODEL: <your exact model id>` and `SKILLS_USED: <names or none>`.
```

Activation is measured from the files the agent actually opened, not from its own claim:
`setup_runs.py` sets the access time of every skill file to 2000-01-01, and `trace.py` lists the
files whose access time changed. The filesystem used `relatime`, which updates the access time
whenever it is older than the modification time.

## Grader

One fresh sub-agent per scenario and per run label. It reads a bundle made by `make_bundles.py`,
which contains the request, the assertions, and both responses labelled X and Y in random order.
The X/Y mapping is kept outside the bundle. For scenarios with a `note` (live web pages), the bundle also carries that note as ground truth; it is never shown to the evaluated agent. Activation assertions are removed from the bundle,
because they are graded from the trace.

```text
You are an independent, read-only grader. Read only <bundle> (do not read any other file). It contains a user request, assertions A1..An, and two assistant responses X and Y. Grade each assertion separately for each response, strictly and literally against the assertion text; mark `uncertain: true` when the call is borderline. A response's overall_pass is true only if every assertion passes. Do not guess which response used any tool.

Write exactly this JSON (no other text) to <bundle-dir>/<ID>.grade.json:
{"scenario":"<ID>","X":{"overall_pass":bool,"checks":[{"id":"A1","pass":bool,"uncertain":bool,"note":"short evidence"}]},"Y":{...same...},"comparison":"one or two sentences on the main quality difference between X and Y beyond the assertions"}
Then return only the JSON.
```

`unblind.py` joins the grades with the mapping.
