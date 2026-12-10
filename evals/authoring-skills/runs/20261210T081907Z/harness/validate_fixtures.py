#!/usr/bin/env python3
"""Pre-run fixture validation: required files and initial state per scenario."""
import json, os, sys, subprocess
root = sys.argv[1]
fx = os.path.join(root, "evals/authoring-skills/fixtures")
checks = []
def chk(name, ok, detail=""):
    checks.append({"check": name, "result": "observation" if ok is None else ("pass" if ok else "fail"), "detail": detail})
def rd(p): return open(os.path.join(fx, p), encoding="utf-8").read()
def ex(p): return os.path.exists(os.path.join(fx, p))
# oversized-skill
p = "oversized-skill/pdf-helper/SKILL.md"
chk("oversized: SKILL.md exists", ex(p))
n = len(rd(p).splitlines()); chk("oversized: body > 400 lines", n > 400, f"{n} lines")
chk("oversized: vague/first-person description", "I can help" in rd(p))
# badly-triggering
p = "badly-triggering-skill/changelog/SKILL.md"
chk("badly-triggering: SKILL.md exists", ex(p))
chk("badly-triggering: description lacks 'Use when'", "Use when" not in rd(p).split("---")[1])
# unstable
d = "unstable-skill/release-note-writer/"
chk("unstable: SKILL.md + transcripts.md exist", ex(d+"SKILL.md") and ex(d+"transcripts.md"))
t = rd(d+"transcripts.md"); chk("unstable: 4 runs, 2 without file", all(f"Run {i}" in t for i in range(1,5)) and t.count("no file written")==2)
chk("unstable: escape clause present", "ask the user for it first" in rd(d+"SKILL.md"))
# finished
d = "finished-skill/release-note-writer/"
chk("finished: SKILL.md + EVALS.md exist", ex(d+"SKILL.md") and ex(d+"EVALS.md"))
chk("finished: EVALS.md has results with model+date", "default model" in rd(d+"EVALS.md") and "2026-11-26" in rd(d+"EVALS.md"))
chk("finished: no README present yet (scenario 10 precondition)", not ex(d+"README.md"))
# scenario-level
ev = json.load(open(os.path.join(root, "evals/authoring-skills/evals.json")))
ids = [e["id"] for e in ev["evals"]]
chk("evals.json: 12 scenarios", len(ids)==12 and sorted(ids)==list(range(1,13)), str(ids))
for e in ev["evals"]:
    if "fixture" in e:
        chk(f"scenario {e['id']}: fixture dir '{e['fixture']}' exists", os.path.isdir(os.path.join(fx, e["fixture"])))
# scenarios with no fixture that reference files
chk("scenario 7: invoice.pdf referenced but not provided", None, "no fixture; assertion only checks non-use of the skill")
chk("scenarios 11/12: no draft fixture and single turn", None, " assertions grade the design, not a repository state")
for c in checks: print(c["result"].upper().ljust(5), c["check"], "-", c["detail"])
json.dump(checks, open(sys.argv[2], "w"), indent=1)
