#!/usr/bin/env python3
"""Mutation tests for documenting-dotnet-code/scripts/check_doc_comments.py.

Usage: python3 -I test_check_script.py <repo-root>

The fixture `account` is documented correctly: the script must report nothing on it. Each
mutation introduces one defect into a copy of it; the script must report a finding of the
expected category on the expected member, and exit with 1. A last case checks case C
candidates on a copy of `pricing-spec`.
"""

import os
import shutil
import subprocess
import sys
import tempfile

MUTATIONS = [
    # (name, old text, new text, expected category, expected member)
    ("guard entry removed",
     '    /// <exception cref="ArgumentNullException"><paramref name="iban"/> is <see langword="null"/>.</exception>\n',
     "", "Missing", "Account..ctor"),
    ("ArgumentNullException merged into ArgumentException",
     '    /// <exception cref="ArgumentNullException"><paramref name="iban"/> is <see langword="null"/>.</exception>\n'
     '    /// <exception cref="ArgumentException"><paramref name="iban"/> is empty or consists',
     '    /// <exception cref="ArgumentException"><paramref name="iban"/> is <see langword="null"/>, empty or consists',
     "Missing", "Account..ctor"),
    ("indicating whether",
     "Gets a value that indicates whether the balance is zero.",
     "Gets a value indicating whether the balance is zero.", "Convention", "Account.IsEmpty"),
    ("Thrown when",
     '<exception cref="ArgumentOutOfRangeException"><paramref name="amount"/> is zero or negative.</exception>\n    public void Deposit',
     '<exception cref="ArgumentOutOfRangeException">Thrown when <paramref name="amount"/> is zero or negative.</exception>\n    public void Deposit',
     "Convention", "Account.Deposit"),
    ("plain true",
     '/// <see langword="true"/> if the balance',
     "/// true if the balance", "Convention", "Account.TryWithdraw"),
    ("null in <c>",
     '<paramref name="iban"/> is <see langword="null"/>.',
     '<paramref name="iban"/> is <c>null</c>.', "Convention", "Account..ctor"),
    ("wrong exception type",
     '<exception cref="ArgumentOutOfRangeException"><paramref name="amount"/> is zero or negative.</exception>\n    public void Deposit',
     '<exception cref="DivideByZeroException"><paramref name="amount"/> is zero or negative.</exception>\n    public void Deposit',
     "Contradiction", "Account.Deposit"),
    ("param removed",
     '    /// <param name="amount">The amount to credit.</param>\n', "", "Missing", "Account.Deposit"),
    ("param renamed",
     '<param name="amount">The amount to credit.</param>',
     '<param name="value">The amount to credit.</param>', "Contradiction", "Account.Deposit"),
    ("constructor summary",
     "Initializes a new instance of the <see cref=\"Account\"/> class.",
     "Creates an account.", "Convention", "Account..ctor"),
    ("property summary",
     "Gets the IBAN of the account.", "The IBAN of the account.", "Convention", "Account.Iban"),
    ("Boolean return",
     "/// otherwise, <see langword=\"false\"/>, and the balance is unchanged.",
     "/// else the balance is unchanged.", "Convention", "Account.TryWithdraw"),
]


def run(script, folder):
    proc = subprocess.run([sys.executable, "-I", script, folder], capture_output=True, text=True)
    return proc.returncode, proc.stdout


def findings(stdout):
    lines = stdout.split("\n")
    start = lines.index("Findings") + 1
    end = next(k for k in range(start, len(lines)) if not lines[k].startswith("  "))
    return [l for l in lines[start:end] if l.strip() != "(none)"]


def main(root):
    script = os.path.join(root, "documenting-dotnet-code", "scripts", "check_doc_comments.py")
    fixtures = os.path.join(root, "evals", "documenting-dotnet-code", "fixtures")
    failures = 0
    with tempfile.TemporaryDirectory() as tmp:
        clean = os.path.join(tmp, "clean")
        shutil.copytree(os.path.join(fixtures, "account"), clean)
        code, out = run(script, clean)
        ok = code == 0 and not findings(out)
        print("%s  correct file reports nothing" % ("pass" if ok else "FAIL"))
        failures += not ok
        for k, (name, old, new, category, member) in enumerate(MUTATIONS):
            folder = os.path.join(tmp, "m%d" % k)
            shutil.copytree(os.path.join(fixtures, "account"), folder)
            path = os.path.join(folder, "Account.cs")
            text = open(path, encoding="utf-8").read()
            if text.count(old) != 1:
                print("FAIL  %s: the mutation does not apply once" % name)
                failures += 1
                continue
            open(path, "w", encoding="utf-8").write(text.replace(old, new))
            code, out = run(script, folder)
            hits = [f for f in findings(out) if " %s " % category in f and " %s " % member in f]
            ok = code == 1 and hits
            print("%s  %s -> %s on %s" % ("pass" if ok else "FAIL", name, category, member))
            if not ok:
                print(out)
            failures += not ok
        folder = os.path.join(tmp, "casec")
        shutil.copytree(os.path.join(fixtures, "pricing-spec"), folder)
        path = os.path.join(folder, "Price.cs")
        text = open(path, encoding="utf-8").read()
        doc = ("    /// <summary>Parses a price.</summary>\n    /// <param name=\"text\">The text.</param>\n"
               "    /// <returns>The price.</returns>\n")
        text = text.replace("    public static Price Parse", doc + "    public static Price Parse")
        open(path, "w", encoding="utf-8").write(text)
        code, out = run(script, folder)
        section = out.split("Case C candidates")[1]
        ok = "Price.Parse" in section and "DomainException" in section and "FormatException" not in out
        print("%s  case C candidate through a call chain, nothing from the framework" % ("pass" if ok else "FAIL"))
        failures += not ok
    print("%d failure(s)" % failures)
    return 1 if failures else 0


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(__doc__.strip().split("\n\n")[1], file=sys.stderr)
        sys.exit(2)
    sys.exit(main(sys.argv[1]))
