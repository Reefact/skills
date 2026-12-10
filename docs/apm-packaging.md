# APM packaging pilot

The two pilot packages are `cold-read-document` and `authoring-decision-records`.
Each skill folder remains the single source of truth and carries its own `apm.yml`.
The initial manifest version, 0.1.0, is a development version; no release or tag is
created until the evaluation and packaging checks have passed. Evals remain outside
the installable folders.

## Dependency

Installing the decision-record skill through APM also requests the cold-read skill.
The relative sibling reference is intentional: for local testing it resolves to the
adjacent directory; for a remote monorepo package it resolves to the same repository
revision. Before independently versioned releases are shipped, evaluate whether to
pin this dependency to a separately validated cold-read tag; do not use a floating
main reference in a stable release.

## Smoke test

Install APM following https://microsoft.github.io/apm/getting-started/installation/
(or the installation link in https://microsoft.github.io/apm/). Record the CLI version.
From a clean temporary consumer directory, with the source repository cloned next to it:

```sh
apm init -y
apm install ../skills/authoring-decision-records --target claude,codex
apm audit
apm deps list
apm install --frozen --target claude,codex
```

Verify that both skills are deployed, that both decision-record templates are present,
that no evaluation fixtures are deployed, and that the generated lockfile records
both packages. Repeat in a second clean consumer using the exact Git commit:

```sh
apm install Reefact/skills/authoring-decision-records#<commit-sha> --target claude,codex
apm audit
```

Also install the cold-read package alone and confirm it does not bring in the
decision-record package. Do not treat a successful install as a behavioural eval.

## Build and release gates

1. Record the behavioural evaluation results for both skills.
2. Validate the local and Git-based smoke tests above.
3. Verify `apm pack --archive` with the installed APM version. Use a temporary APM
   consumer package that depends on the selected skill at the candidate commit
   if the CLI does not pack a root-SKILL.md hybrid directly. Check the archive
   contents, including transitive skills, templates and SHA-256 sidecars.
4. Agree the version and dependency pin; use an immutable package-prefixed Git tag
   (e.g. `cold-read-document-v0.1.0`). Build the candidate from the exact tagged
   commit, publish the archive and checksum as GitHub Release assets, and verify
   a fresh consumer install. Do not publish a tag or release just to test packaging.

Git tags are source releases for APM; ZIP assets are optional distribution bundles,
not a central registry. A future release workflow should implement these gates.
No CI workflow, tag, binary artifact or behavioural test result is claimed by this
preparation commit.

References:
- https://microsoft.github.io/apm/producer/create-a-package/
- https://microsoft.github.io/apm/consumer/install-packages/
- https://microsoft.github.io/apm/producer/release-a-version/
