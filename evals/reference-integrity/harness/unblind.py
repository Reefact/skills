"""Join blinded grades with the hidden mapping. Usage: python3 -I unblind.py <grade-dir> <mapping.json>"""
import json, os, sys

gdir, mp = sys.argv[1:3]
mapping = json.load(open(mp))
for sid in sorted(mapping):
    g = json.load(open(os.path.join(gdir, f"{sid}.grade.json")))
    for lab in ("X", "Y"):
        cond = mapping[sid][lab]
        r = g[lab]
        fails = [c["id"] for c in r["checks"] if not c["pass"]]
        unc = [c["id"] for c in r["checks"] if c.get("uncertain")]
        n = len(r["checks"])
        print(f"{sid} {cond:8} {'PASS' if r['overall_pass'] else 'FAIL'} {n-len(fails)}/{n}"
              f" fails={fails or '-'} uncertain={unc or '-'}")
