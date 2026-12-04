I added doc comments to the five public members in `Customer.cs` that the build flagged with CS1591. The project now builds with no warnings, and the skill's checker finds no problems.

**What I wrote** (in English, as `AGENTS.md` asks):

- **`Customer` (the class):** "Represents a customer, with a name, an email address and a VIP status."
- **Constructor:**
  - The standard "Initializes a new instance of the `Customer` class." summary, plus `<param>` entries for `name` and `email`.
  - One `<exception>` entry per exception type, taken from the constructor's own guards:
    - `ArgumentNullException`: `name` is `null`, or `email` is `null`.
    - `ArgumentException`: `name` is empty or contains only white-space characters.
- **`Name`:** "Gets the name of the customer."
- **`Email`:** "Gets the email address of the customer."
- **`IsVip`:** "Gets or sets a value that indicates whether the customer is a VIP."

I didn't change any code.

**Questions.** I left a few behaviours out of the comments because the code does them but nothing says they are intended:

1. **Constructor, `email`:** the only check is for `null`. An empty string, white space or a badly formatted address is accepted. Is that intended?
   - If it is, I'll leave the comment as it is.
   - If `email` should be checked like `name`, that's a code change. I'd suggest `ArgumentException.ThrowIfNullOrWhiteSpace(email)`, and the comment would then get a matching `ArgumentException` entry. I haven't made that change.
2. **`IsVip` default:** a new customer starts with `IsVip` set to `false`. Should callers be able to rely on that? If yes, I'll add `<value>The default is <see langword="false"/>.</value>`.
3. **`Name` and `Email`:** they return exactly what was passed to the constructor, with no trimming or other cleanup. Is that a promise? If yes, the summaries can say the value is the one given at construction, unchanged.
