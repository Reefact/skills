I added `Total()` to `Panier` in `Panier.cs`:

```csharp
/// <summary>
/// Calcule le montant total du panier.
/// </summary>
/// <returns>La somme des montants des lignes du panier.</returns>
public decimal Total() => _lignes.Sum(ligne => ligne.Montant);
```

An empty basket returns 0. `dotnet build` succeeds with no warnings. The project has `GenerateDocumentationFile` enabled, so the new public method needed a doc comment.

**Language of the doc comments.** No instruction file (`AGENTS.md`, `CLAUDE.md`…) says what language code comments should be in. I wrote this one in French to match the existing ones. Can you confirm French is the rule? If it is, I suggest two things:
- Add one line to a new `AGENTS.md`: "Code comments are written in French; doc comment phrasings are in `.doc-comments.yaml`."
- Add a `.doc-comments.yaml` at the repository root that fixes the standard French wording. For example, a read-only property would always start with "Obtient …" and a constructor would always read "Initialise une nouvelle instance de la classe <see cref="{type}"/>.".

I can draft the file for you to check. I won't write either file until you agree.

**Something I noticed and left as is:** the existing summary of `Panier.Lignes` ("Obtient les lignes du panier.") is fine in French. The documentation checker I ran flags it only because, with no French wording file yet, it compares it against the English "Gets …" wording. Adding the `.doc-comments.yaml` above would clear that warning.
