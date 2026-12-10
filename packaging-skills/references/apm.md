# APM backend

APM (Microsoft Agent Package Manager) supports Git-source packages and additional
distribution forms. Select the intended form before taking action. Check the installed
CLI with `apm --version` and the relevant command's `--help`. Use supported options
only; if unavailable, report the blocker. This reference is sufficient for the normal
Git-source and bundle flows; do not invent support for other formats.

## Contents

- Configure
- Pack: Git source or bundle
- Test
- Publish
- Evidence and sources

## Configure

APM uses `apm.yml` for package metadata and dependencies. A package can be a root
`SKILL.md` folder, or an APM project with `.apm/skills/<name>/SKILL.md`.
For a new native APM project, `apm init -y` is the documented initializer; run it
in staging first to inspect output. Do not run it over valid existing configuration.
For an existing skill folder preserve its layout and resources, including scripts,
templates and references. A manifest can augment a standalone skill with dependencies.

Typical fields are `name`, `version`, `description`, `author` and
`dependencies.apm`. Preserve existing metadata. Do not inject a producer `targets`
restriction merely to run a consumer test. Use consumer target selection instead.
A local dependency path and a remote repository subfolder/ref are distinct resolution
cases. Verify both when relevant; do not replace a dependency silently. Prefer
immutable source refs for release dependencies; do not hand-edit a lockfile.
Generated harness files, build directories, modules and scratch manifests stay
in a separate staging or consumer directory.

## Pack: Git source or bundle

**Git-source release:** the candidate is the exact committed package subfolder at an
immutable Git revision, with the approved manifest version and resolvable dependencies.
No archive is necessary. Inspect the tracked payload and dependency references.
Use the committed candidate, not a dirty working tree. A local checkout or a staged
remote already authorized for testing can support smoke tests; local-path installation
alone does not prove remote reference resolution. Report any unverified distribution path.
Preparing a release does not authorize pushing even to a staging remote.

**Bundle:** use the APM CLI in disposable staging. Verify the selected layout and
manifest against the installed CLI. `apm pack` can produce a plugin bundle;
`apm pack --archive` requests an archive; `-o <output-dir>` selects an output
directory when supported. Select format explicitly if needed and supported by the CLI.
Do not assume the extension or default layout across versions. Where the source layout
does not pack, a staging APM project with the required skill under
`.apm/skills/<name>/` is a possible transformation: copy and verify the full skill
payload and resolve dependencies according to the chosen format. Do not modify the
producer tree or silently drop a dependency to make packing succeed.
Inspect the actual output, including skill metadata, every required resource,
dependencies or their resolution information, and available integrity metadata.
Check for unrelated files and record the archive digest. If no valid artifact is
produced, report the exact blocker rather than declaring completion.

## Test

For each intended target, create a fresh consumer directory with isolated temporary
state; do not install into the producer or globally. Confirm the target is supported
by the installed version and use the explicit target option where supported.

Examples (substitute the actual candidate and supported target values):

- `apm init -y` in the empty consumer.
- `apm install <source-path> --target claude,codex` for local source.
- `apm install <owner>/<repo>/<skill>#<commit-sha> --target claude,codex`
  for a remotely available subfolder at the exact revision.
- `apm install <actual-bundle-path> --target claude,codex` for a bundle.
- `apm deps list`, `apm audit` and `apm install --frozen --target claude,codex`
  where supported and appropriate to the selected format.

Run only the install command matching the candidate. Verify actual deployed skill
folders, all required resources (including translations and templates when present),
dependency versions and recorded commit/file identities in the lockfile. Check that
no unrelated skill or evaluation fixture was deployed. Repeat in clean consumer state
with the same pinned inputs; check lockfile replay where supported. Report installed
files separately from a real harness execution; missing harnesses are not evaluated.
A source test does not qualify an archive, and a successful install of zero files fails.

## Publish

Apply the generic publication gates first, including explicit approval of the version
and destination. For a Git-source release, use a tag at the tested commit, consistent
with the manifest version. In a single-package repo, a conventional tag is `v1.2.3`;
in a monorepo, a package-prefixed tag such as `my-skill-v1.2.3` is supported.
Check local and remote tags; never move or delete a published tag. Push only the
authorized candidate/tag to the agreed remote, not unrelated refs. Confirm the
remote tag resolves to the exact candidate commit and verify a clean install from
that tag. A GitHub Release with a bundle asset is a separate optional operation;
only upload the previously checked bytes if explicitly requested.

`apm publish` is a registry operation, not a Git tag or plugin-bundle release.
The official CLI reference describes an experimental registry feature, a configured
registry and a flat registry archive distinct from a plugin bundle. Registry support
is not qualified by the current pilots. Do not use the CLI's auto-pack-and-upload
as a shortcut: it could publish bytes not tested. If this distribution is requested,
verify actual CLI capability and registry specification, prepare and test a matching
flat archive, and use the verified prebuilt-artifact option only if supported.
Otherwise report the precise unsupported path. Do not enable experimental features
or configure credentials without authorization; never expose tokens.

## Evidence and sources

Documentation consulted 2026-12-10: relevant configuration, source/tag, install,
pack-format and registry sections read; not an exhaustive compatibility review.

- https://microsoft.github.io/apm/producer/create-a-package/
- https://microsoft.github.io/apm/producer/release-a-version/
- https://microsoft.github.io/apm/consumer/install-packages/
- https://microsoft.github.io/apm/reference/cli/pack/
- https://microsoft.github.io/apm/reference/cli/publish/

The APM 0.40.0 baseline reported hollow bundles from root-SKILL.md folders, local
dependency packing failures and installs that exited zero with no deployed files.
These observations were not independently reproduced during reference authoring;
they are diagnostic hypotheses, not universal CLI rules. Verify on the installed
version. Positive archive construction, remote dependency resolution and real
Codex integration remain qualification targets.
