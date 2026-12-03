The main problem is that **the domain service depends directly on infrastructure.** By creating a `SqlConnection` itself, it is tied to ADO.NET, to SQL Server and to a particular schema and connection string. The dependency points the wrong way: the domain layer, which holds your business rules, ends up depending on the data-access technology. It should be the other way around.

## Why it hurts

- **You can't unit test it.** You can't test the business logic in that service without a real database. There's no seam where you could pass in fake orders.
- **The persistence choice is hard-coded.** Moving to EF Core or Dapper, adding a cache, splitting the database or reading orders from another service all mean editing domain code.
- **Mixed responsibilities.** Each method handles SQL text, opening and disposing the connection, mapping from `SqlDataReader` and business rules all at once. A schema change can break domain code.
- **Hidden configuration dependency.** The service has to get a connection string from somewhere, often a static, `ConfigurationManager` or an `IConfiguration` passed deep into the domain. Its constructor doesn't show what it really needs.
- **Lifetime and transaction control is in the wrong place.** If one request calls two services, each opens its own connection. You can't easily wrap them in one transaction or unit of work. Connection lifetime is also no longer under the control of ASP.NET Core's DI scope.

## The fix: invert the dependency

Have the domain declare what it needs as an abstraction it owns, and implement that abstraction in the infrastructure layer:

```csharp
// Domain (or Application) project: no reference to Microsoft.Data.SqlClient
public interface IOrderRepository
{
    Task<IReadOnlyList<Order>> GetByCustomerAsync(int customerId, CancellationToken ct);
}

public class OrderService
{
    private readonly IOrderRepository _orders;
    public OrderService(IOrderRepository orders) => _orders = orders;

    public async Task<decimal> GetOutstandingTotalAsync(int customerId, CancellationToken ct)
    {
        var orders = await _orders.GetByCustomerAsync(customerId, ct);
        return orders.Where(o => !o.IsPaid).Sum(o => o.Total);   // pure business logic
    }
}

// Infrastructure project: the only place that knows about SQL
public class SqlOrderRepository : IOrderRepository
{
    private readonly string _connectionString;
    public SqlOrderRepository(IOptions<DbOptions> options) => _connectionString = options.Value.Orders;

    public async Task<IReadOnlyList<Order>> GetByCustomerAsync(int customerId, CancellationToken ct)
    {
        await using var conn = new SqlConnection(_connectionString);
        // ... query and map to Order
    }
}

// Composition root (Program.cs)
builder.Services.AddScoped<IOrderRepository, SqlOrderRepository>();
builder.Services.AddScoped<OrderService>();
```

The project references then go: `Api → Application/Domain ← Infrastructure`, with the API project wiring them together. The domain project should have **no** reference to `Microsoft.Data.SqlClient`. You can enforce that with project references or an architecture test (for example NetArchTest or ArchUnitNET).

## Points to check as well

- **Endpoint → service:** make sure the endpoint receives `OrderService` (or an interface for it) through DI instead of creating it with `new`. Otherwise the same coupling just moves up a layer.
- **Shape the interface around domain needs.** Use something like `GetByCustomerAsync` rather than a generic `Query(string sql)` or `IQueryable<Order>`, which would let persistence details leak back in.
- **Don't over-correct.** If the "domain service" really just loads data and returns it, with no rules, you may not need a domain layer for it. A thin query handler that talks to the database directly (CQRS read side) is a legitimate choice. The coupling only becomes a problem when business logic and data access are tangled together.

If you can share the actual code for the service and endpoint, I can point to the specific lines and suggest a concrete refactoring.
