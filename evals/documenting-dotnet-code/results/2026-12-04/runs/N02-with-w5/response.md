They do different jobs and show up in different places.

**`<summary>`** is the short description of the member, usually one or two sentences. IntelliSense shows it in tooltips and completion lists, and generated docs (DocFX, Sandcastle) use it as the one-line description in member tables. It should say what the member is or does, so a caller can pick the right member at a glance.

**`<remarks>`** holds anything else worth knowing that doesn't fit in the summary: usage notes, threading or performance behaviour, edge cases, how it relates to other members, longer examples or background. IntelliSense usually doesn't show it (Visual Studio doesn't), so it mostly appears on the full documentation page.

```csharp
/// <summary>
/// Returns the cached value for <paramref name="key"/>, or loads it if it is missing.
/// </summary>
/// <remarks>
/// Safe to call from multiple threads. If two callers ask for the same missing key
/// at the same time, the loader runs only once and both callers get the same result.
/// Entries expire after <see cref="CacheOptions.Ttl"/>.
/// </remarks>
public T GetOrLoad(string key) { ... }
```

A simple rule: if a caller needs it to choose or call the member correctly, put it in `<summary>` (or in `<param>`, `<returns>` or `<exception>`). If it's detail that only some readers need, put it in `<remarks>`. Most members need only a `<summary>`.
