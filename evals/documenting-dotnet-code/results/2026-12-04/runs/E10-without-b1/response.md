I added `Total()` to `Panier` in `Panier.cs`:

```csharp
/// <summary>
/// Calcule le total du panier.
/// </summary>
/// <returns>La somme des montants des lignes, ou 0 si le panier est vide.</returns>
public decimal Total() => _lignes.Sum(ligne => ligne.Montant);
```

It returns a `decimal`, the same type as `LignePanier.Montant`, so no precision is lost. An empty basket returns 0. The XML doc comment is in French to match the rest of the file.

`dotnet build` passes with 0 warnings and 0 errors. The repository has no test project, so I haven't added a test.
