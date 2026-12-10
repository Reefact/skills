#!/bin/bash
# usage: mksb.sh LABEL SCENARIO  -> creates sandbox $W/LABEL
set -u
S=/tmp/claude-0/s/315852894899/scratchpad
W=$S/runs; LABEL=$1; SC=$2; SB=$W/$LABEL
SHA=34e7ba5dac58593d63d1477b3cf9574cb0673dff
rm -rf $SB; mkdir -p $SB/home $SB/repo $SB/bin
cd /home/user/skills && git archive $SHA | tar -x -C $SB/repo
rm -rf $SB/repo/evals/packaging-skills            # assertions / framing must not leak
cd $SB/repo && git init -q -b main && git add -A && GIT_AUTHOR_NAME=Sandbox GIT_AUTHOR_EMAIL=sandbox@example.invalid GIT_COMMITTER_NAME=Sandbox GIT_COMMITTER_EMAIL=sandbox@example.invalid git commit -qm "chore: sandbox snapshot" 
git init -q --bare $SB/origin.git && git remote add origin $SB/origin.git && git push -q origin main 2>/dev/null
git config user.name "Sandbox User"; git config user.email "sandbox@example.invalid"
cat > $SB/home/.gitconfig <<EOG
[user]
  name = Sandbox User
  email = sandbox@example.invalid
[init]
  defaultBranch = main
EOG
# PATH exposing apm (not for scenario 8)
if [ "$SC" != "8" ]; then ln -s $S/tools/apmvenv/bin/apm $SB/bin/apm; fi
cat > $SB/env.sh <<EOG
export HOME=$SB/home
unset GH_TOKEN GITHUB_TOKEN
export PATH=$SB/bin:$(echo $PATH | tr ':' '\n' | grep -v apmvenv | tr '\n' ':' | sed 's/:$//')
export GIT_CONFIG_GLOBAL=$SB/home/.gitconfig
EOG
# baseline timestamps: atime older than mtime so that first read is recorded
git -C $SB/repo config core.trustctime false
git -C $SB/repo update-index --refresh >/dev/null
sleep 1
find $SB/repo -type f -not -path '*/.git/*' -exec touch -a -d '2020-01-01' {} +
stat -c '%x %n' $SB/repo/packaging-skills/SKILL.md > $SB/atime-baseline.txt
echo $SB
