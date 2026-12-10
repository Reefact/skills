#!/bin/bash
# setup.sh <scenario> <fixture|none> <attempt>
S=/tmp/claude-0/s/674204391790/scratchpad; R=/home/user/skills/evals/authoring-decision-records
D=$S/work/s$1-a$3; rm -rf $D; mkdir -p $D
[ "$2" != none ] && cp -a $R/fixtures/$2/. $D/
cd $D && git init -q && git config user.email e@x && git config user.name eval && git add -A && git commit -q --allow-empty -m "initial fixture state" && git tag turn0
E=$R/runs/20261210T081918Z/scenario-$(printf %02d $1)/attempt-$3/turn-0; mkdir -p $E
git ls-files > $E/tree.txt; echo "fixture=$2 files=$(wc -l <$E/tree.txt) config=$(test -f .decision-records.yaml && echo yes || echo no)" > $E/precondition.txt
echo $D
