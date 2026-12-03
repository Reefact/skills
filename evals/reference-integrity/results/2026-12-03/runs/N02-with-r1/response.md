The main problem is that **your domain layer depends on infrastructure**. The domain service, which should hold business rules, is tied to a specific database technology (SQL Server through ADO.NET), a connection string and the shape of your tables. Clean, Onion and Hexagonal architecture all exist to prevent this: dependencies should point *inward*, toward the domain, not outward from it toward the database.

## What this coupling costs you

1. **Testability.** You can't unit-test the business logic in `OrderService` without a real SQL Server. Every test turns into an integration test: slow, fragile and dependent on seeded data.
2. **Persistence leaks into the domain.** SQL, column names, `SqlDataReader` mapping and connection handling end up next to the business rules. A schema change forces you to edit domain code.
3. **Swapping technology is hard.** Moving to EF Core, Dapper, Postgres, a cache or a remote API means rewriting the domain service, not just replacing an adapter.
4. **Connection and transaction management is scattered.** If the service calls `new SqlConnection(...)` itself, it controls connection lifetime and transactions. You can't easily wrap several operations in one unit of work, and the connection string may be read from config inside the domain, or worse, hard-coded.
5. **Hidden dependency.** `new` is invisible to the DI container and to callers. The constructor doesn't tell you that this class needs a database.
6. **Project references point the wrong way.** If the Domain project references `Microsoft.Data.SqlClient`, the build itself enforces the wrong dependency direction.

## The usual fix: dependency inversion with a repository (port and adapter)

Define what the domain *needs* in the domain, and implement it in infrastructure:

```csharp
// Domain project: no reference to SqlClient
public interface IOrderRepository
{
    Task<IReadOnlyList<Order>> GetByCustomerAsync(CustomerId customerId, CancellationToken ct);
}

public class OrderService
{
    private readonly IOrderRepository _orders;
    public OrderService(IOrderRepository orders) => _orders = orders;

    public async Task<OrderSummary> SummarizeAsync(CustomerId id, CancellationToken ct)
    {
        var orders = await _orders.GetByCustomerAsync(id, ct);
        // pure business logic here
    }
}
```

```csharp
// Infrastructure project: references Domain and SqlClient
public class SqlOrderRepository : IOrderRepository
{
    private readonly string _connectionString;
    public SqlOrderRepository(IOptions<DbOptions> options) => _connectionString = options.Value.ConnectionString;

    public async Task<IReadOnlyList<Order>> GetByCustomerAsync(CustomerId customerId, CancellationToken ct)
    {
        await using var conn = new SqlConnection(_connectionString);
        // query and map rows to Order
    }
}
```

```csharp
// Composition root (Program.cs) is the only place that knows both sides
builder.Services.AddScoped<IOrderRepository, SqlOrderRepository>();
builder.Services.AddScoped<OrderService>();
```

The dependency graph becomes **API → Domain ← Infrastructure**. The domain references nothing technical, and you can test `OrderService` with an in-memory fake or a mock of `IOrderRepository`.

A few practical notes:

- **Keep the interface domain-shaped.** Name methods after what the domain asks for (`GetByCustomerAsync`), and return domain objects, not `DataTable`s or `IQueryable`s that leak query concerns back in.
- **If you use EF Core**, injecting `DbContext` into the domain recreates the same coupling, just with a different library. Keep it behind the repository, or, if you deliberately accept EF as part of the domain, make that an explicit, recorded choice.
- **For read-only queries** (lists, reports), a separate query service or a CQRS read side that talks to the database directly is often simpler than forcing everything through the domain. The rule is about the *domain* depending on infrastructure, not about forbidding SQL in the application.
- **Check the endpoint too.** It should depend on `OrderService` (or an application-layer interface) injected through DI, and not create the service with `new` either.

In short: the domain service knows *how* orders are stored when it should only know *that* it can get them. Invert that dependency behind an interface the domain owns.
