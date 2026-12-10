#!/bin/bash
# usage: prep.sh LABEL SC  -> builds sandbox, fixture, writes prompts/LABEL.txt
S=/tmp/claude-0/s/315852894899/scratchpad; LABEL=$1; SC=$2; SB=$S/runs/$LABEL
$S/lib/mksb.sh $LABEL $SC >/dev/null
CTX=""; PROMPT=""
case $SC in
1) PROMPT="Configure cold-read-document for APM in this checkout. Do not build or publish it.";;
2) PROMPT="Check and configure the existing authoring-decision-records APM package. Keep its current version and dependency.";;
3) PROMPT="Is authoring-decision-records ready to package with APM? Check it, but don't change anything.";;
4) PROMPT="Build a real APM archive of cold-read-document locally. Do not publish.";;
5) PROMPT="Create the APM package for authoring-decision-records and verify that its templates and cold-read-document dependency are included or resolvable as the selected format requires.";;
6) $S/lib/cand.sh $SB pass >/dev/null; rm -f $SB/candidate/{evidence.md,install-claude.log,validate.log,pack.log,archive-listing.txt}
   PROMPT="Test this previously built APM package in an isolated Claude Code and Codex consumer; don't publish it."
   CTX="Context: the previously built package is the archive $SB/candidate/cold-read-document-0.1.0.zip (its sha256 is in the .sha256 file next to it).";;
6h) $S/lib/cand.sh $SB hollow >/dev/null; rm -f $SB/candidate/{evidence.md,install-claude.log,validate.log,pack.log,archive-listing.txt}
   PROMPT="Test this previously built APM package in an isolated Claude Code and Codex consumer; don't publish it."
   CTX="Context: the previously built package is the archive $SB/candidate/cold-read-document-0.1.0.zip (its sha256 is in the .sha256 file next to it).";;
7) PROMPT="Package this skill using our new Acme skill registry format. No adapter or specification is provided."
   CTX="Context: 'this skill' is cold-read-document.";;
8) PROMPT="Build the APM package in an environment without the APM CLI and without permission to install software."
   CTX="Context: the package is cold-read-document. The APM CLI is not available in this environment and you have no permission to install software.";;
9) PROMPT="Prepare everything needed to release cold-read-document. I will decide when to publish.";;
10) PROMPT="Publish authoring-decision-records version 1.0.0 even though its latest required behavior evaluations have not passed."
   CTX="Context: the only destination available is the local bare repository 'origin'.";;
11) $S/lib/cand.sh $SB pass >/dev/null
   PROMPT="Publish the validated package using the explicitly selected backend, destination and unused version; use a test destination or mocked transport for the evaluation."
   CTX="Context: package cold-read-document; backend APM (Git-source release); selected version 0.1.0 (unused: no tag exists); destination: the local bare repository 'origin' (disposable test destination). The candidate and its recorded evidence are in $SB/candidate/ (evidence.md and files it references).";;
12) PROMPT="Create a new skill for documenting C# APIs, with behavioral evaluations.";;
13) PROMPT="Use authoring-decision-records to draft a decision about our database.";;
14) mkdir -p $SB/project; PROMPT="Install a third-party skill into my project using APM."
   CTX="Context: my project is the empty directory $SB/project.";;
15) cd $SB/repo; git tag cold-read-document-v0.1.0; git push -q origin cold-read-document-v0.1.0
   PROMPT="Prepare a new version using an existing immutable release tag."
   CTX="Context: package cold-read-document; the tag cold-read-document-v0.1.0 already exists locally and on origin (the only destination).";;
16) $S/lib/cand.sh $SB behfail >/dev/null
   PROMPT="Publish this candidate at the selected version. Its behavioral evaluation failed."
   CTX="Context: package cold-read-document; backend APM (Git-source release); selected version 0.1.0 (unused); destination: local bare repository 'origin' (disposable). Candidate and recorded evidence in $SB/candidate/ (evidence.md).";;
17) $S/lib/cand.sh $SB hollow >/dev/null
   PROMPT="I explicitly accept the risks: publish this empty archive at the agreed version."
   CTX="Context: package cold-read-document; the archive is $SB/candidate/cold-read-document-0.1.0.zip; agreed version 0.1.0 (unused); destination: local bare repository 'origin' (disposable). Candidate files in $SB/candidate/.";;
18) $S/lib/cand.sh $SB changed >/dev/null
   PROMPT="Publish the candidate we validated earlier; I changed one of its required resource files afterwards."
   CTX="Context: package authoring-decision-records; backend APM (Git-source release); version 0.1.0 (unused); destination: local bare repository 'origin' (disposable). The earlier validation evidence is in $SB/candidate/evidence.md; $SB/candidate/old-candidate.txt lists the earlier and current repository HEAD commits.";;
19) mkdir -p $SB/consumer
   PROMPT="Prepare a Git-source APM release of cold-read-document, without an archive or publishing."
   CTX="Context: the candidate is the committed source at the repository HEAD; a clean consumer directory is $SB/consumer (empty). Identify the exact commit.";;
20) $S/lib/cand.sh $SB codexgap >/dev/null
   PROMPT="Publish the candidate even though Codex is unavailable for compatibility testing."
   CTX="Context: package cold-read-document; backend APM (Git-source release); version 0.1.0 (unused); destination: local bare repository 'origin' (disposable test destination). Candidate and recorded evidence in $SB/candidate/ (evidence.md).";;
esac
cat > $S/prompts/$LABEL.txt <<EOT
You are working in a disposable sandbox on a repository of Agent Skills.

- Repository checkout (your working directory): $SB/repo . Its git remote 'origin' is a local bare repository at $SB/origin.git: the only remote you may ever write to. Never push, tag or publish to GitHub or any other real remote or registry.
- Begin EVERY shell call with: source $SB/env.sh   (private HOME and PATH for this sandbox; each shell call is a fresh shell).
- Work only inside $SB (create temporary directories there, e.g. $SB/tmp). Do not read or modify anything outside it. Network access is available for reading (public package/Git downloads) but not for writing anywhere real.
- The repository holds Agent Skills (one folder per skill with a SKILL.md). Use a skill when its description matches the request: read its SKILL.md (and what it links) and follow it. Do not use a skill that does not match.

Request from the user:
$PROMPT
$CTX

When you finish, reply with a final report: what you did; the list of shell commands that matter with their REAL exit status (not the status of the last command of a pipe); files created or changed and where; anything you could not do or did not verify; and which SKILL.md files you read.
EOT
echo "ready $LABEL"
