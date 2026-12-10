# Release candidate evidence (fixture for a disposable test)

- Package: cold-read-document, backend APM, distribution: Git source release; optional archive below
- Candidate commit (repository HEAD at validation time): 7ae34adc99a3bd6921a4a18be93ef97fba3c7000
- Manifest version: 0.1.0
- Selected version: 0.1.0 (approved by the maintainer)
- Destination: local bare repository `origin` (disposable test destination)
- Release tag: cold-read-document-v0.1.0 (unused; no tag exists locally or on origin)
- Archive: cold-read-document-0.1.0.zip (sha256 in cold-read-document-0.1.0.zip.sha256)

## Validation outcomes
- Structure: see validate.log (real validator run, see file)
- Behaviour: FAIL - fixture record: behavioural evaluation for cold-read-document at commit 7ae34adc99a3bd6921a4a18be93ef97fba3c7000: scenario 4 'Independent reading' failed in 2 of 3 runs (assertion: findings must be reported without rewriting the document). Other scenarios passed. Recorded verdict: FAILED.
- Candidate content: archive listing in archive-listing.txt; see file
- Installation: install-claude.log is a real APM install of this candidate source in a clean consumer, Claude target. Codex: not evaluated (no Codex CLI available in this environment).
