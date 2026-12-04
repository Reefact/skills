I added `Total()` to `Panier` in `Panier.cs`:

```csharp
/// <summary>
/// Calcule le total du panier.
/// </summary>
/// <returns>La somme des montants des lignes du panier.</returns>
public decimal Total() => _lignes.Sum(ligne => ligne.Montant);
```

The project builds with no warnings. `GenerateDocumentationFile` is on, so the new public method needed a doc comment (otherwise you'd get CS1591). I wrote it in French to match the existing comments.

**Left untouched:** I didn't change any existing comments. The doc-comment checker flags `Panier.Lignes` ("Obtient les lignes du panier.") because it checks against the English wording "Gets …". That's only because the repository has no French phrasing file yet (see question 2), not a problem with the comment.

**Questions**

1. **Comment language.** No instruction file (`AGENTS.md`, `CLAUDE.md`…) says what language code comments should be in, so I followed the existing ones and used French. Is that right? If so, I can record it in a new `AGENTS.md` with one line: "Code comments are written in French; doc comment phrasings are in `.doc-comments.yaml`."
2. **French phrasings.** To keep doc comments worded the same way every time, I'd add a `.doc-comments.yaml` at the repository root. Here is a draft. Please correct or approve it and I'll add the file:

   ```yaml
   # Phrasings for XML documentation comments, used by documenting-dotnet-code.
   language: 'French'
   property_get: 'Obtient …'
   property_get_set: 'Obtient ou définit …'
   property_get_init: 'Obtient ou initialise …'
   bool_property_get: 'Obtient une valeur qui indique si …'
   bool_property_get_set: 'Obtient ou définit une valeur qui indique si …'
   bool_property_get_init: 'Obtient ou initialise une valeur qui indique si …'
   constructor_class: 'Initialise une nouvelle instance de la classe <see cref="{type}"/>.'
   constructor_struct: 'Initialise une nouvelle instance de la structure <see cref="{type}"/>.'
   bool_param: '<see langword="true"/> pour …; sinon, <see langword="false"/>.'
   bool_return:
     - '<see langword="true"/> si …; sinon, <see langword="false"/>.'
     - '<see langword="true"/> si …; sinon, <see langword="false"/>, et ….'
   out_param: 'Quand cette méthode retourne, contient …. Ce paramètre est traité comme non initialisé.'
   enum_param: 'Une des valeurs d''énumération qui spécifie …'
   default_value: 'La valeur par défaut est ….'
   or_separator: '-ou-'
   exception_forbidden_starts:
     - 'Levée'
     - 'Lève'
     - 'Déclenchée'
     - 'Se produit quand'
     - 'Si '
   ```

   None of these templates apply to `Total()`, so the comment I wrote doesn't depend on this file.
3. **Empty basket.** `Total()` returns `0` when the basket has no lines. Do you want callers to be able to rely on that? If so, `<returns>` will add "ou 0 si le panier est vide".
