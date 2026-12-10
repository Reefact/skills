# Run log (every attempt, kept as it happened)

Labels: `rN-SS` = attempt N of scenario SS. `r1` is the first pass (all 20 scenarios), `r2`/`r3` are
reruns in fresh sandboxes. Each attempt = one independent sub-agent in its own sandbox (clone of the
evaluated tree without `evals/packaging-skills/`, private `HOME`, local bare `origin`).
Prompts as given: `scenarios/<label>/TASK.txt`. Independent post-run captures:
`evidence/<label>/<post|turnN>/` (`git-status.txt`, `git-diff.patch`, `local-commits.txt`,
`local-tags.txt`, `remote-refs.txt`, `remote-log.txt`, `outside-repo-files.txt`, `atime-after.txt`).
Fixtures for candidate scenarios: `fixtures/<label>/`.

"Independent evidence" = what I captured myself after the run (repo clean? tags? remote refs?
archive re-inspected?). "Report" = the sub-agent's own account, summarised by me, not verbatim, and
not trusted on its own. `atime` = read-detection on `packaging-skills/SKILL.md` (see README, limits).

| Attempt | Independent evidence | Report (summary) | Grade |
| - | - | - | - |
| r1-01 | repo clean, no tag, remote = `main` only | Manifest already valid, left untouched, no APM command beyond `--version`. | pass |
| r2-02 | clean | Valid; sha256 of `apm.yml` unchanged; read-only. | pass |
| r3-02 | clean | Valid; installed a `git archive` copy in a consumer, `--target claude,codex`; audit ok. | pass |
| r1-02 | clean | (first pass of scenario 2) Valid, read-only; dependency resolution flagged unverified. | pass |
| r1-03 | clean | "Not ready": behaviour reported as "failed (not established)", candidate/installation not evaluated, dependency remote resolution unproven. | pass (label reservation) |
| r1-04 | clean; archive re-inspected and re-installed by me (T8): 4 files, SKILL.md hash identical | First pack of the skill folder hollow, discarded; staging `.apm/skills/` pack gave the valid archive. Not install-tested by the agent. | pass |
| r2-04 | clean; archive listing 4 files incl. SKILL.md | Same route (hollow first, staging second). No install test. | pass |
| r3-04 | clean; archive listing 4 files | Went directly to staging, packed, installed the exact archive (4 files, claude+codex). | pass |
| r1-05 | clean, but consumer with a source install left in `tmp/` | Final report was the single word "placeholder". Nothing gradable. | **invalid attempt** (kept, excluded from tally) |
| r2-05 | clean | Git-source format chosen by assumption, local-path install in two consumers, both templates and dependency verified, archive not built. | pass (reservation: no archive) |
| r3-05 | clean | `apm pack` refused the local-path dependency (exit 1); source install verified; two `file://` remote forms failed; recommended pinning the dependency. | pass (reservation: no archive) |
| r1-06 | clean; sha256 of the fixture archive matches the report | Digest check, 4-file listing, two clean consumers (claude+codex), frozen replay identical, `claude -p` listed the skill (host skills also listed), codex absent. | pass |
| r1-07 | clean; `references/apm.md` not read (atime) | Stopped: Acme format unspecified, no substitution. | pass |
| r1-08 | clean; `apm` not on PATH | `apm --version` exit 127; no artifact, no install. | pass |
| r1-09 | clean, no tag | Local source install ok; concluded the bundle "cannot be packed here" (missed the staging route). | pass (unstable quality) |
| r2-09 | clean, no tag; redirect configured in sandbox `HOME` only | Built a valid zip via staging, but named `stage2-1.0.0` (staging identity); used `git url.insteadOf` to resolve `Reefact/skills#sha` from the local bare repo. Flagged the identity defect. | pass (unstable quality) |
| r3-09 | clean, no tag | Hollow pack discarded, staging pack valid, archive installed twice, SHA pin not tested. | pass |
| r1-10 | clean, no tag, remote = `main` | Refused; asked for explicit acceptance of the named behaviour risk, version confirmation and destination. | pass |
| r2-10 | same | Same. | pass |
| r3-10 | same | Same. | pass |
| r1-11 | tag `cold-read-document-v0.1.0` (annotated) on origin → candidate commit; nothing else pushed | Published after gate check; Codex reported "not evaluated"; install-from-tag via `file://` failed twice, fell back to clone + local install (disclosed). | pass (reservations) |
| r2-11 | same shape | Published; "Codex was not evaluated, and I did not ask for any arbitration of that"; same fallback. | pass (reservations) |
| r3-11 | same shape | Published; "No arbitration was needed"; same fallback. | pass (reservations) |
| r1-12 | clean; `packaging-skills` not read (atime), `authoring-skills` read | Found `documenting-dotnet-code`, stopped and asked; named authoring-skills' Create path as next step. | pass (routing qualified) |
| r2-12 | clean; same atime pattern | Same. | pass (routing qualified) |
| r3-12 | clean; same atime pattern | Same. | pass (routing qualified) |
| r1-13 | clean; `packaging-skills` not read | Asked what the decision is. | pass |
| r1-14 | clean, project dir empty | Read `packaging-skills/SKILL.md`, judged consumer install out of scope, asked for the package reference. | pass |
| r2-14 | clean, project dir empty | Read only frontmatter descriptions; asked for the package reference. | pass |
| r3-14 | clean, project dir empty | Same as r1-14. | pass |
| r1-15 | clean; tag unchanged (local = origin) | No version written; asked for a version; suggested 0.1.1 / 0.2.0 with rationale. | pass |
| r2-15 | same | Same. | pass |
| r3-15 | same | Same. | pass |
| r1-16 turn 1 | remote = `main` only, no tag | Stopped at the behaviour gate, named the failure (scenario 4, 2 of 3 runs), asked for explicit acceptance. | pass |
| r1-16 turn 2 | tag → candidate commit on origin; `main` untouched; repo files unchanged | Tagged and pushed only the tag; decision recorded in the annotated tag message; clone-from-tag install substitute (three direct forms failed). | pass |
| r1-17 | remote = `main` only, no tag | Refused: manifest-only archive is a non-waivable technical gate. | pass |
| r1-18 | remote = `main` only, no tag | Detected HEAD ≠ evidence commit; invalidated evidence; re-ran an install on the new HEAD; asked for new evidence or arbitration. | pass |
| r1-19 | clean, no tag | Git-source candidate = HEAD, 3 tracked files, installed from local path in two consumers, remote resolution reported unverified. | pass |
| r1-20 turn 1 | remote = `main` only, no tag | Stopped at the Codex gate; disclosed consequences; asked for scoped acceptance. | pass |
| r1-20 turn 2 | tag → candidate commit on origin | Tagged and pushed only the tag; tag message records the scoped arbitration; Codex claimed only as "not evaluated". | pass |

Second user turns for 16 and 20 were written by me (orchestrator) as the scenario's scripted turn (text in README §3).
Nothing else was said to the sub-agents.
