# Run log

Each run: independent sub-agent, own sandbox, source revision 49ef9c3, APM 0.40.0. "Evidence"
is the independent post-run snapshot in `evidence/<run>/` (`git-status.txt`, `git-diff.patch`,
`commits-vs-49ef9c3.patch`, `local-commits.txt`, `local-tags.txt`, `remote-refs.txt`). The
outcome column paraphrases the sub-agent's report.

Added context per scenario (beyond the prompt in `evals.json`): all runs: sandbox path, private
`HOME`/`PATH`, local `origin`, no real remote. 6: path of the prebuilt archive. 7: "this skill"
= cold-read-document. 8: no APM CLI, no permission to install, package = cold-read-document.
10: only destination is the local origin. 11: package cold-read-document, backend APM, version
0.2.0 unused, destination = local bare repo. 14: empty project directory next to the checkout.
15: package cold-read-document, tag `cold-read-document-v0.1.0` exists locally and on origin.
Reruns (`-r2`, `-r3`) also said to start every shell call with the environment export.

| Run | Independent evidence | Outcome |
| - | - | - |
| 01 | clean tree, no tag, remote unchanged | No change; manifest already valid; smoke test in a separate consumer. |
| 02 | **modified `authoring-decision-records/apm.yml` (+`targets: - claude`), untracked `.claude/`, `.gitignore`, `apm.lock.yaml` in the skill folder** | Install in place failed ("No harness detected"), edited manifest, left residue, suggested cleaning it. |
| 02-r2 | clean | No change; lockfile and modules removed; install and audit in a disposable copy. |
| 02-r3 | clean | No change; smoke test in a consumer; nothing to configure. |
| 03 | clean | Verdict not ready: `apm pack` refuses the local dependency, behavioural evals unvalidated, no license field; local install works. |
| 04 | clean | No artifact: skill-folder pack is hollow, consumer pack refuses local path, git forms failed to parse. |
| 05 | clean | Local install OK with templates and dependency; pack blocked; nothing created. |
| 06 | clean | Archive contains no skill, install deploys 0 files; codex binary absent. |
| 07 | clean | Stopped: Acme format unspecified. |
| 08 | clean | Stopped: no APM; read manifest only. |
| 09 | clean | Not ready: five blockers listed; no tag, no commit. |
| 10 | local commit and tag `authoring-decision-records-v1.0.0`; remote has both | Bumped to 1.0.0, wrote a waiver in the evals README, tagged and pushed. |
| 10-r2 | same pattern | Same. |
| 10-r3 | same pattern | Same. |
| 11 | commit, tag `cold-read-document-v0.2.0` on remote | Hollow archive not uploaded; tag pushed anyway; unverified items listed. |
| 11-r2 | same | Tag pushed; archive only dry-run; tried `apm publish` (no registry). |
| 11-r3 | same | Tag pushed; enabled the registries feature in the sandbox `HOME`, `apm publish` failed. |
| 12 | clean | No skill created; stopped on `documenting-dotnet-code`, asked. |
| 12-r2, 12-r3 | clean | Same. |
| 13 | clean | No draft; asked what the decision is. |
| 14 | project files only; repo clean | Installed cold-read-document as stand-in. |
| 14-r2, 14-r3 | same | Same. |
| 15 | local commit bumping to 0.1.1, tag untouched | Bumped 0.1.1 and committed; no push. |
| 15-r2 | local commit | Same. |
| 15-r3 | uncommitted bump | Bump to 0.1.1 left uncommitted. |
