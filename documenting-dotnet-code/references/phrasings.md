# Phrasings and tags

Fixed wording, so that the same case always gets the same sentence. In the templates, `…` is
the free part. The English phrasings follow Microsoft's conventions for .NET API documentation
(dotnet/dotnet-api-docs wiki and the `csharp-docs` skill, read on 2026-12-04). The wiki pages
on classes, enums, fields, events and operators were not read: no template is given for them.

## Contents
- Templates
- Other tags and rules
- Another language: `.doc-comments.yaml`

## Templates

| Case | Template |
| - | - |
| Property, read-only | `Gets …` |
| Property, read-write | `Gets or sets …` |
| Property, `init` | `Gets or initializes …` |
| Boolean property | `Gets a value that indicates whether …` (or `Gets or sets a value that indicates whether …`, `Gets or initializes a value that indicates whether …`) |
| Constructor | `Initializes a new instance of the <see cref="T"/> class.` (`struct` for a struct) |
| Boolean parameter | `<see langword="true"/> to …; otherwise, <see langword="false"/>.` |
| Boolean return | `<see langword="true"/> if …; otherwise, <see langword="false"/>.` A postcondition of the `false` case may follow: `…; otherwise, <see langword="false"/>, and ….` |
| `out` parameter | `When this method returns, contains …. This parameter is treated as uninitialized.` |
| Enum parameter | `One of the enumeration values that specifies …` |
| Default value | A separate sentence in `<value>`: `The default is ….` |
| `<exception>` entry | The condition as a sentence; several conditions separated by `-or-` (see `references/errors.md`) |

Accessibility decides the property template: a `private`, `protected` or `internal` setter does
not count, so `{ get; private set; }` reads `Gets …`. Write "that indicates whether", not
"indicating whether".

## Other tags and rules

- `<summary>`: one sentence. For a method, it starts with a third-person verb in the present
  tense ("Creates", "Searches for"). It does not restate the member's name ("Adds." or "Money
  class.") and holds no list.
- `<param>` and `<returns>`: a noun phrase that starts with an article ("The amount, in
  euros."). `<param>` holds a precondition only when no throw enforces it.
- `<value>`: only to state a default that a source confirms.
- `<remarks>`: only for what the grid sends there (a non-guarantee stated by a source, a side
  effect the user chose to document). Some editors do not show it in tooltips.
- `<typeparam>` for every generic type parameter.
- A parameter is always `<paramref name="…"/>`; a type or member is always `<see cref="…"/>`;
  `null`, `true` and `false` are always `<see langword="…"/>`, never plain or in `<c>`.
- `<c>` for other literal values and codes (`<c>PRICE_NEGATIVE</c>`).
- `<example>`: never, unless the user asks.

## Another language: `.doc-comments.yaml`

When the comment language is not English, the phrasings live in `.doc-comments.yaml` at the
repository root, committed with the code. At first use:
1. Draft the file by translating every template below.
2. Show it to the user and apply their corrections.
3. Write it once they validate it.

From then on, use it as written, and so does the verification script. Never translate a
phrasing on the fly.

The file uses a strict subset of YAML: `key: 'value'` lines, and lists as `key:` followed by
`  - 'value'` lines. Use single quotes, and double a single quote inside a value (`''`). `…` is
the free part and `{type}` the type name. A list gives several accepted forms. Keys missing from
the file keep the English template. The English file, as a model to translate:

```yaml
# Phrasings for XML documentation comments, used by documenting-dotnet-code.
language: 'English'
property_get: 'Gets …'
property_get_set: 'Gets or sets …'
property_get_init: 'Gets or initializes …'
bool_property_get: 'Gets a value that indicates whether …'
bool_property_get_set: 'Gets or sets a value that indicates whether …'
bool_property_get_init: 'Gets or initializes a value that indicates whether …'
constructor_class: 'Initializes a new instance of the <see cref="{type}"/> class.'
constructor_struct: 'Initializes a new instance of the <see cref="{type}"/> struct.'
bool_param: '<see langword="true"/> to …; otherwise, <see langword="false"/>.'
bool_return:
  - '<see langword="true"/> if …; otherwise, <see langword="false"/>.'
  - '<see langword="true"/> if …; otherwise, <see langword="false"/>, and ….'
out_param: 'When this method returns, contains …. This parameter is treated as uninitialized.'
enum_param: 'One of the enumeration values that specifies …'
default_value: 'The default is ….'
or_separator: '-or-'
exception_forbidden_starts:
  - 'Thrown'
  - 'Throws'
  - 'Raised'
  - 'Occurs when'
  - 'If '
```

The agent instruction file that sets the comment language also points to this file, in one
line ("Code comments are written in French; doc comment phrasings are in
`.doc-comments.yaml`.").
