namespace Crm;

public sealed class Customer
{
    public Customer(string name, string email)
    {
        ArgumentException.ThrowIfNullOrWhiteSpace(name);
        ArgumentNullException.ThrowIfNull(email);

        Name = name;
        Email = email;
    }

    public string Name { get; }

    public string Email { get; }

    public bool IsVip { get; set; }
}
