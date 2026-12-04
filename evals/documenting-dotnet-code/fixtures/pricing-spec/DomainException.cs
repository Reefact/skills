namespace Shop.Pricing;

/// <summary>
/// Represents the violation of a business rule.
/// </summary>
public sealed class DomainException : Exception
{
    /// <summary>
    /// Initializes a new instance of the <see cref="DomainException"/> class.
    /// </summary>
    /// <param name="code">The stable code of the violated rule.</param>
    public DomainException(string code) : base(code) => Code = code;

    /// <summary>
    /// Gets the stable code of the violated rule.
    /// </summary>
    public string Code { get; }
}
