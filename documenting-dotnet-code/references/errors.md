# Documenting errors

## Contents
- Which thrown exceptions are documented
- Guard helpers
- Writing an exception entry
- Errors returned as values
- Interfaces and base members

## Which thrown exceptions are documented

| Case | Where the `throw` is | Documented? |
| - | - | - |
| A | In the member itself, guards included | Always, whatever the nullable context: a nullable annotation binds no caller with nullable disabled, the guard runs anyway. To remove the noise, the user removes the guard, not its entry. |
| B | Outside the repository's code: the framework, a library, a delegate or comparer the caller supplies | Never, unless the user asks. Examples: `IOException` from `File.ReadAllText`, `FormatException` from `decimal.Parse`, `KeyNotFoundException` from a dictionary indexer, `InvalidOperationException` from `First()`. |
| C | In the repository's code, outside the member: a specification object, a value object, a private validation method | Only when a source confirms that it belongs to the contract: the user, a specification, or a test that asserts the rejection through this member. Otherwise it is a question. An exception type defined in the repository is a hint, never a source. |

A constructor initializer (`: this(…)`) is part of the constructor: the guards of the
constructor it chains to are case A.

The verification script lists case C candidates by following the member's calls into
repository code, call chain included. It recognises calls by name: a call through an interface
or a virtual member may be missed, so read the callees too. Ask, for example:
"`Price.FromEuros` calls `NonNegativeAmount.Ensure`, which throws `DomainException` for a
negative amount. Is that part of `FromEuros`'s contract?"

## Guard helpers

| Call | Entries to write |
| - | - |
| `ArgumentNullException.ThrowIfNull(x)` | `ArgumentNullException`: `<paramref name="x"/> is <see langword="null"/>.` |
| `ArgumentException.ThrowIfNullOrEmpty(x)` | `ArgumentNullException`: `<paramref name="x"/> is <see langword="null"/>.`; `ArgumentException`: `<paramref name="x"/> is empty.` |
| `ArgumentException.ThrowIfNullOrWhiteSpace(x)` | `ArgumentNullException`: `<paramref name="x"/> is <see langword="null"/>.`; `ArgumentException`: `<paramref name="x"/> is empty or consists only of white-space characters.` |
| `ArgumentOutOfRangeException.ThrowIfNegative(x)` | `ArgumentOutOfRangeException`: `<paramref name="x"/> is negative.` |
| `ArgumentOutOfRangeException.ThrowIfNegativeOrZero(x)` | `ArgumentOutOfRangeException`: `<paramref name="x"/> is zero or negative.` |
| `ArgumentOutOfRangeException.ThrowIfZero(x)` | `ArgumentOutOfRangeException`: `<paramref name="x"/> is zero.` |
| `ArgumentOutOfRangeException.ThrowIfGreaterThan(x, max)` (and `…OrEqual`, `LessThan…`) | `ArgumentOutOfRangeException`: `<paramref name="x"/> is greater than <paramref name="max"/>.` (or the bound as written in the code) |
| `ObjectDisposedException.ThrowIf(disposed, this)` | `ObjectDisposedException`: `The current instance has been disposed.` |

`ArgumentNullException` derives from `ArgumentException`, but the two get separate entries: a
caller catches them separately.

## Writing an exception entry

- The entry is the condition, as a complete sentence. Never start with "Thrown when", "Throws"
  or "If".
- One entry per exception type. Order the entries by the type's first appearance in the code.
  Several conditions of one type go in one entry, separated by `-or-`:

```csharp
/// <exception cref="ArgumentNullException">
/// <paramref name="source"/> is <see langword="null"/>.
/// -or-
/// <paramref name="target"/> is <see langword="null"/>.
/// </exception>
```

- A state condition names the state: `The shipment has already been delivered.`
- A generic exception type that can carry any error (a domain exception) names the specific
  error: `The amount is negative (error <c>PRICE_NEGATIVE</c>).`

## Errors returned as values

When failure is a value (`Outcome<T>`, `Result<T, E>`, a union type), there is no `<exception>`.
`<returns>` states the success case with its condition, then each failure case with its
condition. Each error is named with `<see cref>` to the member that defines it, plus its code if
it has one:

```csharp
/// <returns>
/// A successful outcome that carries the duration when <paramref name="minutes"/> is zero or
/// greater; otherwise, a failed outcome that carries
/// <see cref="DurationError.Negative(int)"/> (code <c>DURATION_NEGATIVE</c>).
/// </returns>
```

The type says which errors are possible. The comment says when each one occurs.

## Interfaces and base members

- The exceptions an interface or abstract member allows are documented on that member, so that
  `<inheritdoc/>` passes them on to every implementation.
- An implementation writes `/// <inheritdoc/>` alone.
- When an implementation throws something the base comment does not mention, or behaves
  differently, it gets a full comment that states the difference. Report the gap in the base
  comment too.
- A public member that is not part of the interface gets its own full comment.
