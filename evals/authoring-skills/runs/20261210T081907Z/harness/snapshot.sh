#!/bin/bash
# usage: snapshot.sh <workdir> <label>  -- status incl. untracked, full diff vs initial, file hashes
W=$1; L=$2; cd $W/repo
mkdir -p ../snap/$L
git status --porcelain --untracked-files=all > ../snap/$L/status.txt
git add -A -N . 2>/dev/null; git diff $(cat ../initial.sha) --binary > ../snap/$L/diff.patch
find . -path ./.git -prune -o -type f -print0 | sort -z | xargs -0 sha256sum > ../snap/$L/files.sha256
