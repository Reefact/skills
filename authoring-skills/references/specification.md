# Agent Skills format: what is required

Source: <https://agentskills.io/specification>, read in full on 2026-11-26. Notes are paraphrased.

## Contents
- Layout
- Frontmatter
- Loading and size
- Validation

## Layout
A skill is a folder holding `SKILL.md` (required). Optional folders: `scripts/` (code the agent
runs), `references/` (documents read on demand), `assets/` (templates, images, data). Other
files are allowed.

## Frontmatter
| Field | Required | Rule |
| - | - | - |
| `name` | yes | 1-64 characters, lowercase letters, digits, hyphens; no leading, trailing or double hyphen; equals the folder name |
| `description` | yes | 1-1024 characters; says what the skill does and when to use it; contains the keywords that identify the task |
| `license` | no | a licence name or a bundled licence file |
| `compatibility` | no | up to 500 characters; only for real environment needs (tools, network) |
| `metadata` | no | string-to-string map; use distinctive keys |
| `allowed-tools` | no | space-separated pre-approved tools; experimental, support varies |

The body has no format rule. Useful content: steps, input/output examples, edge cases.

## Loading and size
1. Name and description (about 100 tokens) are loaded for every installed skill.
2. The whole `SKILL.md` is loaded when the skill triggers: under about 5000 tokens, under 500 lines.
3. Other files load only when needed. Scripts can run without entering the context.

References use relative paths from the skill root and stay one level deep from `SKILL.md`.
Keep each reference file focused: small files cost less context.

## Validation
The reference library `skills-ref` runs `skills-ref validate ./my-skill` and checks the
frontmatter and the naming rules. `scripts/validate_skill.py` in this skill covers the same
rules plus the size and link checks from `best-practices.md`, with the standard library only.
