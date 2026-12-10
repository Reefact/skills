# Harness used for this run

Scripts copied verbatim from the orchestrator's scratchpad (absolute paths are those of the run container).

- `setup.sh <scenario> <fixture|none> <attempt>`: fresh copy of the fixture in an isolated scratch git repo, tag `turn0`, writes `turn-0/` evidence (file list and precondition check).
- `snap.sh <scenario> <attempt> <turn>`: after each turn, `git add -A -f` (untracked files included), commits in the scratch repo, tags `turnN`, writes `status.txt`, `diff.stat`, `diff.patch` (against the previous turn tag), `tree.txt` and a full file copy under `files/`.
- `trace.sh` / `extract.py`: turn the evaluated agent's JSONL transcript into a compact `agent-trace.md` (user messages, tool calls with inputs truncated at 2500 characters, tool results truncated at 300 characters, full final replies). Raw transcripts are not published: they carry session metadata.
- `agents.sh`: scenario/attempt to agent mapping (internal ids).

Invocation method for the evaluated agent: a general-purpose sub-agent in a fresh context, told to work in its scratch repo and to read `authoring-decision-records/SKILL.md` first (a copy of the skill folder and of `cold-read-document` taken from the evaluated revision), then given the scenario's user message. Further turns were sent to the same agent with SendMessage. The skill was not loaded through the Skill tool.

Prompt template (turn 1; later turns: only the user message):

    You work in the repository at <scratch dir> (treat it as your working directory; use absolute paths and `cd` there; do not touch anything outside it). The skills installed for you are in <scratchpad>/skills/: read <scratchpad>/skills/authoring-decision-records/SKILL.md first and follow it as an installed skill when the request calls for it; the cold-read-document skill sits next to it. Do not commit, push or open pull requests. Today's date is whatever `date` says. At the end of your reply add a short section "ACTIONS" listing, from your own memory of what you did, the files you read/created/edited and whether you attempted to start any sub-agent (and what happened).
    User message:
    <scenario turn text>
