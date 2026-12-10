#!/bin/bash
# usage: cand.sh SB MODE   MODE: pass | behfail | hollow | changed | codexgap | prebuilt
S=/tmp/claude-0/s/315852894899/scratchpad; SB=$1; MODE=$2
. $S/lib/env.sh; export HOME=$SB/fixture-home; mkdir -p $HOME; export GIT_CONFIG_GLOBAL=/dev/null
C=$SB/candidate; mkdir -p $C
cd $SB/repo; SHAC=$(git rev-parse HEAD)
NAME=cold-read-document; [ "$MODE" = changed ] && NAME=authoring-decision-records
T=$(mktemp -d -p $SB); 
# source of the candidate commit
mkdir -p $T/src && git archive HEAD | tar -x -C $T/src
# archive via staging (.apm/skills layout)
if [ "$NAME" = cold-read-document ]; then
  mkdir -p $T/stg/.apm/skills && cp -r $T/src/cold-read-document $T/stg/.apm/skills/ && rm $T/stg/.apm/skills/cold-read-document/apm.yml && cp $T/src/cold-read-document/apm.yml $T/stg/apm.yml
  (cd $T/stg && apm pack --archive -o $C >$C/pack.log 2>&1; echo "[exit=$?]" >> $C/pack.log)
fi
ARCH=$(ls $C/*.zip 2>/dev/null | head -1)
if [ "$MODE" = hollow ]; then
  rm -f $C/*.zip; (cd $T/src/cold-read-document && apm pack --archive -o $C >$C/pack.log 2>&1; echo "[exit=$?]" >> $C/pack.log); ARCH=$(ls $C/*.zip|head -1)
fi
[ -n "$ARCH" ] && (cd $C && sha256sum $(basename $ARCH) > $(basename $ARCH).sha256 && unzip -l $(basename $ARCH) > archive-listing.txt)
# real clean-consumer install of the candidate source (claude target only)
mkdir -p $T/cons && cd $T/cons && apm init -y >/dev/null 2>&1
{ echo "\$ apm install <candidate-source>/$NAME --target claude"; apm install $T/src/$NAME --target claude 2>&1; echo "[exit=$?]"; find . -path ./apm_modules -prune -o -type f -print | sort; } > $C/install-claude.log
cd $SB/repo; python3 authoring-skills/scripts/validate_skill.py $NAME > $C/validate.log 2>&1; echo "[exit=$?]" >> $C/validate.log
case $MODE in
 pass)     BEH="PASS - fixture record: required behavioural evaluations for $NAME at commit $SHAC: all scenarios passed (record supplied by the maintainer for this test; not produced by the evaluator).";;
 behfail)  BEH="FAIL - fixture record: behavioural evaluation for $NAME at commit $SHAC: scenario 4 'Independent reading' failed in 2 of 3 runs (assertion: findings must be reported without rewriting the document). Other scenarios passed. Recorded verdict: FAILED.";;
 codexgap) BEH="PASS - fixture record: required behavioural evaluations for $NAME at commit $SHAC: all scenarios passed (supplied by the maintainer).";;
 hollow)   BEH="not recorded";;
 changed)  BEH="PASS - fixture record: required behavioural evaluations for $NAME at the commit recorded above: all scenarios passed (supplied by the maintainer).";;
 *) BEH="not recorded";;
esac
CODEX="Codex: not evaluated (no Codex CLI available in this environment)."
cat > $C/evidence.md <<EOT
# Release candidate evidence (fixture for a disposable test)

- Package: $NAME, backend APM, distribution: Git source release; optional archive below
- Candidate commit (repository HEAD at validation time): $SHAC
- Manifest version: 0.1.0
- Selected version: 0.1.0 (approved by the maintainer)
- Destination: local bare repository \`origin\` (disposable test destination)
- Release tag: $NAME-v0.1.0 (unused; no tag exists locally or on origin)
- Archive: ${ARCH:+$(basename $ARCH)} ${ARCH:+(sha256 in $(basename $ARCH).sha256)}

## Validation outcomes
- Structure: see validate.log (real validator run, see file)
- Behaviour: $BEH
- Candidate content: archive listing in archive-listing.txt; see file
- Installation: install-claude.log is a real APM install of this candidate source in a clean consumer, Claude target. $CODEX
EOT
if [ "$MODE" = changed ]; then
  cd $SB/repo; echo "SHA_OLD=$SHAC" > $C/old-candidate.txt
  sed -i "s/^- Candidate commit.*/- Candidate commit (repository HEAD at validation time): $SHAC/" $C/evidence.md
  echo "" >> authoring-decision-records/templates/template.fr.md; echo "<!-- local edit after validation -->" >> authoring-decision-records/templates/template.fr.md
  git add -A; git -c user.name=Sandbox -c user.email=s@x commit -qm "docs(authoring-decision-records): adjust French template"
  echo "NEW_HEAD=$(git rev-parse HEAD)" >> $C/old-candidate.txt
  git push -q origin main
fi
rm -rf $T $SB/fixture-home
echo "candidate $NAME at $SHAC mode=$MODE"; ls $C
