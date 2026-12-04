"""Report which skill files each run read, from atimes reset to 2000-01-01 at setup.

Usage: python3 -I trace.py <runs-root> [label]
"""
import os, sys

root = sys.argv[1]
label = sys.argv[2] if len(sys.argv) > 2 else ""
for run in sorted(os.listdir(root)):
    if label and not run.endswith(label):
        continue
    sk = os.path.join(root, run, "skills")
    read = []
    for dp, _, fs in os.walk(sk):
        for f in fs:
            p = os.path.join(dp, f)
            if os.stat(p).st_atime > 1e9:  # later than 2001
                read.append(os.path.relpath(p, sk))
    resp = os.path.exists(os.path.join(root, run, "response.md"))
    print(f"{run:28} response={'yes' if resp else 'NO '} read={sorted(read) or '-'}")
