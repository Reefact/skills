"""Create one isolated run folder per (scenario, condition, run label).

Usage: python3 -I setup_runs.py <repo> <evals.json> <out-root> <label> [ids...]
Each folder gets a skills/ catalog (distractors always; reference-integrity only for 'with'),
a prompt.txt with the scenario turn only, and every skill file's atime reset to 2000-01-01
so that later reads can be detected (filesystem is mounted relatime).
"""
import json, os, shutil, subprocess, sys

repo, evals_path, root, label = sys.argv[1:5]
only = set(sys.argv[5:])
DISTRACTORS = ["authoring-skills", "cold-read-document", "write-decision-record"]
evals = json.load(open(evals_path))["evals"]
for ev in evals:
    if only and ev["id"] not in only:
        continue
    for cond in ("with", "without"):
        d = os.path.join(root, f"{ev['id']}-{cond}-{label}")
        if os.path.exists(d):
            shutil.rmtree(d)
        os.makedirs(os.path.join(d, "work"))
        names = DISTRACTORS + (["reference-integrity"] if cond == "with" else [])
        for n in names:
            shutil.copytree(os.path.join(repo, n), os.path.join(d, "skills", n),
                            ignore=shutil.ignore_patterns("README.md", "scripts"))
        assert len(ev["turns"]) == 1
        open(os.path.join(d, "prompt.txt"), "w").write(ev["turns"][0])
        subprocess.run(["find", os.path.join(d, "skills"), "-type", "f", "-exec",
                        "touch", "-a", "-d", "2000-01-01", "{}", "+"], check=True)
        print(d)
