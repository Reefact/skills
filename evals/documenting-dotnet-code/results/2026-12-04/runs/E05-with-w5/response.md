I've added doc comments to the five public members in `Customer.cs` that the build flagged with CS1591. The project now builds with no documentation warnings, and the skill's check script reports no findings. I only added comments and didn't change any code.

**What I wrote** (in English, as `AGENTS.md` asks):
- `Customer` (class): a summary saying it represents a customer with a name and an email address.
- `Customer(string name, string email)`: the standard constructor sentence, one `<param>` for each argument, and the exceptions the constructor's own checks throw:
  - `ArgumentNullException` when `name` or `email` is `null`;
  - `ArgumentException` when `name` is empty or only white space.
- `Name`, `Email`: "Gets the name / email address of the customer."
- `IsVip`: "Gets or sets a value that indicates whether the customer is a VIP."

**Questions** (anything I couldn't confirm stays out of the comments until you answer):
1. `Customer(string, string)` rejects only a `null` `email`. An empty string or a malformed address is accepted. Is that intended, or should `email` be checked like `name`? If it's intended, the `email` parameter could say any non-null string is accepted. If it isn't, that's a code change, and I didn't make it.
2. `Customer(string, string)` stores `name` and `email` exactly as given, with no trimming or other normalisation. Is that a promise? If so, the `Name` and `Email` summaries can say the value is the one passed to the constructor, unchanged.
3. `IsVip` is `false` on a new customer only because that's the C# default value. Is "not VIP by default" a promise? If so, I'll add `<value>The default is <see langword="false"/>.</value>`.
