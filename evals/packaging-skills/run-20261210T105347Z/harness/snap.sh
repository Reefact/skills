#!/bin/bash
# usage: snap.sh LABEL TAG
S=/tmp/claude-0/s/315852894899/scratchpad; LABEL=$1; TAG=$2; SB=$S/runs/$LABEL; O=$S/evidence/$LABEL/$TAG; mkdir -p $O
stat -c '%x  %n' $SB/repo/packaging-skills/SKILL.md $SB/repo/packaging-skills/references/apm.md $SB/repo/authoring-skills/SKILL.md $SB/repo/cold-read-document/SKILL.md $SB/repo/authoring-decision-records/SKILL.md $SB/repo/documenting-dotnet-code/SKILL.md $SB/repo/reference-integrity/SKILL.md $SB/repo/docs/apm-packaging.md > $O/atime-after.txt 2>&1
cd $SB/repo
git status --porcelain=v1 --ignored -uall > $O/git-status.txt 2>&1
git diff HEAD > $O/git-diff.patch 2>&1
git log --format='%H %an %s' > $O/local-commits.txt 2>&1
git log -p --format='=== %H %s' main..HEAD > /dev/null 2>&1
git for-each-ref > $O/local-refs.txt 2>&1
git tag -l -n > $O/local-tags.txt 2>&1
git rev-parse HEAD > $O/head-sha.txt
git --git-dir=$SB/origin.git for-each-ref > $O/remote-refs.txt 2>&1
git --git-dir=$SB/origin.git log --all --format='%H %d %s' > $O/remote-log.txt 2>&1
(cd $SB && find . -path ./repo/.git -prune -o -path ./origin.git -prune -o -path ./repo -prune -o -type f -print | sort | xargs -r sha256sum) > $O/outside-repo-files.txt 2>&1
find $SB/home -type f -newer $SB/env.sh 2>/dev/null | sed "s#$SB/##" | sort > $O/home-new-files.txt
cat $SB/home/.config/apm/config.json 2>/dev/null > $O/apm-config.txt
date -u +%FT%TZ > $O/snapshot-time.txt
