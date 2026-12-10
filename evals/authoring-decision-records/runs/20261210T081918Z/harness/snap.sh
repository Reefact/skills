#!/bin/bash
# snap.sh <scenario> <attempt> <turn>
S=/tmp/claude-0/s/674204391790/scratchpad; R=/home/user/skills/evals/authoring-decision-records
D=$S/work/s$1-a$2; cd $D || exit 1
E=$R/runs/20261210T081918Z/scenario-$(printf %02d $1)/attempt-$2/turn-$3; mkdir -p $E
git add -A -f; PREV=turn$(($3-1))
git status --short > $E/status.txt
git diff --cached --stat $PREV > $E/diff.stat; git diff --cached $PREV > $E/diff.patch
git commit -q --allow-empty -m "state after turn $3"; git tag turn$3
git ls-files > $E/tree.txt
mkdir -p $E/files; git ls-files | while read f; do mkdir -p "$E/files/$(dirname "$f")"; cp "$f" "$E/files/$f"; done
echo "commits-made-by-agent: $(git log --oneline | grep -vc 'initial fixture\|state after')"; cat $E/status.txt; cat $E/diff.stat
