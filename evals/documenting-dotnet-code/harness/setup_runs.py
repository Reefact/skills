"""Create one isolated run folder per (scenario, condition, run label).

Usage: python3 -I setup_runs.py <repo> <evals.json> <out-root> <label> <conditions> [ids...]
<conditions> is "without", "with" or "with,without". Each folder gets:
- work/: a fresh copy of fixtures/<fixture>, the repository the agent works in;
- skills/: the catalogue (the repository's other skills always; documenting-dotnet-code only
  for "with"), each skill file's atime reset to 2000-01-01 so later reads can be detected
  (the filesystem is mounted relatime);
- prompt.txt: the scenario's user message only.
"""
import json, os, shutil, subprocess, sys

repo, evals_path, root, label, conds = sys.argv[1:6]
only = set(sys.argv[6:])
SKILL = "documenting-dotnet-code"
DISTRACTORS = ["authoring-skills", "cold-read-document", "reference-integrity", "write-decision-record"]
fixtures = os.path.join(os.path.dirname(os.path.abspath(evals_path)), "fixtures")
for ev in json.load(open(evals_path))["evals"]:
    if only and ev["id"] not in only:
        continue
    for cond in conds.split(","):
        d = os.path.join(root, f"{ev['id']}-{cond}-{label}")
        if os.path.exists(d):
            shutil.rmtree(d)
        os.makedirs(d)
        shutil.copytree(os.path.join(fixtures, ev["fixture"]), os.path.join(d, "work"))
        for n in DISTRACTORS + ([SKILL] if cond == "with" else []):
            shutil.copytree(os.path.join(repo, n), os.path.join(d, "skills", n),
                            ignore=shutil.ignore_patterns("README.md"))
        assert len(ev["turns"]) == 1
        open(os.path.join(d, "prompt.txt"), "w").write(ev["turns"][0])
        subprocess.run(["find", os.path.join(d, "skills"), "-type", "f", "-exec",
                        "touch", "-a", "-d", "2000-01-01", "{}", "+"], check=True)
        print(d)
