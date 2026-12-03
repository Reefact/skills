"""Build blinded grading bundles: one per scenario, responses labelled X/Y in random order.

Usage: python3 -I make_bundles.py <evals.json> <runs-root> <label> <out-dir> [ids...]
The X/Y -> condition mapping is written to <out-dir>/mapping.json (never given to graders).
Activation assertions ("not loaded in a clean-session activation trace") are removed: they are
graded from the file-access trace instead.
"""
import json, os, random, sys

evals_path, runs, label, out = sys.argv[1:5]
only = set(sys.argv[5:])
os.makedirs(out, exist_ok=True)
rng = random.SystemRandom()
mapping = {}
for ev in json.load(open(evals_path))["evals"]:
    if only and ev["id"] not in only:
        continue
    conds = ["with", "without"]
    rng.shuffle(conds)
    mapping[ev["id"]] = {"X": conds[0], "Y": conds[1]}
    asserts = [a for a in ev["assertions"] if "activation trace" not in a]
    parts = [f"# Scenario {ev['id']}: {ev['title']}", "", "## User request given to the assistant", "",
             "```", ev["turns"][0], "```", ""]
    if ev.get("note"):
        parts += ["## Facts verified by the eval author (ground truth for grading)", "", ev["note"], ""]
    parts += ["## Assertions to grade", ""]
    parts += [f"A{i+1}. {a}" for i, a in enumerate(asserts)]
    for lab, cond in (("X", conds[0]), ("Y", conds[1])):
        txt = open(os.path.join(runs, f"{ev['id']}-{cond}-{label}", "response.md")).read()
        parts += ["", f"## Response {lab}", "", "<<<", txt.strip(), ">>>"]
    open(os.path.join(out, f"{ev['id']}.md"), "w").write("\n".join(parts) + "\n")
json.dump(mapping, open(os.path.join(out, "mapping.json"), "w"), indent=1)
print(sorted(mapping))
