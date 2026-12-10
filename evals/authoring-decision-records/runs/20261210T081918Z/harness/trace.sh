#!/bin/bash
# trace.sh <scenario> <attempt> <turn>  (cumulative compact trace of the agent up to now)
S=/tmp/claude-0/s/674204391790/scratchpad; R=/home/user/skills/evals/authoring-decision-records/runs/20261210T081918Z
T=/tmp/claude-0/-home-user-skills/7b8b6b4e-5a67-5255-80a0-601baee86975/tasks
source $S/bin/agents.sh; id=${A[$1_$2]:-${A[$1]}}
python3 $S/bin/extract.py $T/$id.output $R/scenario-$(printf %02d $1)/attempt-$2/turn-$3/agent-trace.md
