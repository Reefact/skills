#!/bin/bash
# usage: setup.sh <scenario-id> <fixture|-> <with|without>
set -e
S=/tmp/claude-0/s/007159801568/scratchpad; R=/home/user/skills
id=$(printf %02d $1); fx=$2; cond=$3
W=$S/runs/$id-$cond; rm -rf $W; mkdir -p $W/repo
if [ "$fx" != "-" ]; then cp -r $R/evals/authoring-skills/fixtures/$fx/. $W/repo/; fi
if [ "$cond" = with ]; then mkdir -p $W/skills && cp -r $R/authoring-skills $W/skills/authoring-skills; fi
cd $W/repo && git init -q && git config user.email e@x && git config user.name eval
if [ "$fx" = "-" ]; then touch .gitkeep; fi
git add -A && git commit -qm "fixture initial state"
git rev-parse HEAD > ../initial.sha
$S/h/snapshot.sh $W initial
