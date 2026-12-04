They do different jobs, and tools treat them differently.

**`<summary>`: the short description, shown everywhere**
- One or two sentences saying what the type or member is or does.
- IntelliSense shows it in tooltips and completion lists, and doc generators (DocFX, Sandcastle, the Microsoft Learn API pages) use it as the one-line description in member tables.
- It should make sense on its own, because that's usually how people see it: in a tooltip, without the rest of the docs.
- When analyzers such as CS1591 or StyleCop's SA1600 ask for documentation, this is the tag they check for.

**`<remarks>`: extra detail, shown only on the full documentation page**
- Optional. Use it for anything that would make the summary too long: usage notes, caveats, thread-safety, performance, how the member relates to other APIs, examples of when to use it or not.
- Visual Studio's IntelliSense doesn't show it in quick info (Rider and some other tools show more). Generated docs put it in a "Remarks" section on the member's own page.
- It can be long and can contain `<para>`, `<list>`, `<code>`, `<see cref="..."/>` and so on.

```csharp
/// <summary>
/// Gets the cached value for the specified key, or creates and caches it if absent.
/// </summary>
/// <remarks>
/// <para>
/// The factory may run more than once if several threads ask for the same missing key
/// at the same time; only one result is stored.
/// </para>
/// <para>
/// Entries expire according to <see cref="CacheOptions.SlidingExpiration"/>.
/// </para>
/// </remarks>
public TValue GetOrAdd(TKey key, Func<TKey, TValue> factory) { ... }
```

**Rule of thumb:** if a caller needs it to pick the right member, it goes in `<summary>`. If they only need it once they've chosen the member and want to use it correctly, it goes in `<remarks>`. Parameters, return values and exceptions have their own tags (`<param>`, `<returns>`, `<exception>`), so don't put those in either one.
