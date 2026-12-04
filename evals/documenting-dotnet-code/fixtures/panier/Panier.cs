namespace Boutique;

/// <summary>
/// Représente le panier d'un client.
/// </summary>
public sealed class Panier
{
    private readonly List<LignePanier> _lignes = new();

    /// <summary>
    /// Obtient les lignes du panier.
    /// </summary>
    public IReadOnlyList<LignePanier> Lignes => _lignes;

    /// <summary>
    /// Ajoute une ligne au panier.
    /// </summary>
    /// <param name="ligne">La ligne à ajouter.</param>
    /// <exception cref="ArgumentNullException"><paramref name="ligne"/> est <see langword="null"/>.</exception>
    public void Ajouter(LignePanier ligne)
    {
        ArgumentNullException.ThrowIfNull(ligne);
        _lignes.Add(ligne);
    }
}

/// <summary>
/// Représente une ligne du panier.
/// </summary>
/// <param name="Reference">La référence du produit.</param>
/// <param name="Montant">Le montant de la ligne.</param>
public sealed record LignePanier(string Reference, decimal Montant);
