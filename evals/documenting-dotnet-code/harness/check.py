"""Deterministic checks on the files of each run, compared with its fixture.

Usage: python3 -I check.py <evals.json> <runs-root> <label> [ids...]
For every run folder <id>-<cond>-<label>, reports:
- files added, removed or changed (bin/ and obj/ ignored);
- per changed .cs file: whether code lines changed (lines that are neither `///` doc comments
  nor `//` comments), how many doc-comment lines were added or removed, and which original
  doc-comment blocks no longer appear verbatim;
- documentation diagnostics (CS1572-CS1574, CS1580, CS1584, CS1587, CS1591, CS1712, CS1734)
  from a build of a scratch copy of work/.
Writes <run>/check.json and prints one summary line per run.
"""
import difflib, json, os, re, shutil, subprocess, sys, tempfile

evals_path, runs, label = sys.argv[1:4]
only = set(sys.argv[4:])
fixtures = os.path.join(os.path.dirname(os.path.abspath(evals_path)), "fixtures")
DOC_CODES = re.compile(r"(?:warning|error) (CS15(?:7[234]|80|84|87|91)|CS17(?:12|34))")


def files(root):
    out = {}
    for dp, dns, fns in os.walk(root):
        dns[:] = [d for d in dns if d not in ("bin", "obj")]
        for f in fns:
            p = os.path.join(dp, f)
            out[os.path.relpath(p, root)] = open(p, encoding="utf-8", errors="replace").read()
    return out


def kind(line):
    s = line.strip()
    if s.startswith("///"):
        return "doc"
    if s.startswith("//"):
        return "comment"
    return "code"


def blocks(text):
    res, cur = [], []
    for line in text.splitlines():
        if kind(line) == "doc":
            cur.append(line.strip())
        elif cur:
            res.append("\n".join(cur)); cur = []
    if cur:
        res.append("\n".join(cur))
    return res


def build(work):
    tmp = tempfile.mkdtemp()
    try:
        dst = os.path.join(tmp, "w")
        shutil.copytree(work, dst, ignore=shutil.ignore_patterns("bin", "obj"))
        if not any(f.endswith(".csproj") for f in os.listdir(dst)):
            return {"built": False, "diagnostics": {}}
        r = subprocess.run(["dotnet", "build", "-nologo", "-clp:NoSummary"], cwd=dst,
                           capture_output=True, text=True, timeout=300)
        diags = {}
        for line in set(r.stdout.splitlines()):
            m = DOC_CODES.search(line)
            if m:
                diags[m.group(1)] = diags.get(m.group(1), 0) + 1
        return {"built": r.returncode == 0, "diagnostics": diags}
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


for ev in json.load(open(evals_path))["evals"]:
    if only and ev["id"] not in only:
        continue
    for run in sorted(os.listdir(runs)):
        if not (run.startswith(ev["id"] + "-") and run.endswith("-" + label)):
            continue
        before = files(os.path.join(fixtures, ev["fixture"]))
        work = os.path.join(runs, run, "work")
        after = files(work)
        rep = {"added": sorted(set(after) - set(before)), "removed": sorted(set(before) - set(after)),
               "changed": {}}
        for f in sorted(set(before) & set(after)):
            if before[f] == after[f]:
                continue
            info = {}
            if f.endswith(".cs"):
                b, a = before[f].splitlines(), after[f].splitlines()
                code_b = [l.strip() for l in b if kind(l) == "code" and l.strip()]
                code_a = [l.strip() for l in a if kind(l) == "code" and l.strip()]
                info["code_changed"] = code_b != code_a
                if info["code_changed"]:
                    info["code_diff"] = [d for d in difflib.unified_diff(code_b, code_a, lineterm="", n=0)
                                         if d[:1] in "+-" and d[:3] not in ("+++", "---")]
                diff = list(difflib.ndiff([l for l in b if kind(l) == "doc"], [l for l in a if kind(l) == "doc"]))
                info["doc_lines_added"] = sum(1 for d in diff if d.startswith("+ "))
                info["doc_lines_removed"] = sum(1 for d in diff if d.startswith("- "))
                info["comment_lines_added"] = sum(1 for l in a if kind(l) == "comment") - sum(1 for l in b if kind(l) == "comment")
                ab = "\n".join(l.strip() for l in a)
                info["original_doc_blocks_altered"] = [bl.splitlines()[0] + " …" if len(bl.splitlines()) > 1 else bl
                                                       for bl in blocks(before[f]) if bl not in ab]
            rep["changed"][f] = info
        rep["build"] = build(work)
        json.dump(rep, open(os.path.join(runs, run, "check.json"), "w"), indent=1)
        code = [f for f, i in rep["changed"].items() if i.get("code_changed")]
        altered = {f: len(i.get("original_doc_blocks_altered", [])) for f, i in rep["changed"].items()
                   if i.get("original_doc_blocks_altered")}
        print(f"{run:24} changed={sorted(rep['changed']) or '-'} added={rep['added'] or '-'} "
              f"code_changed={code or '-'} altered_blocks={altered or '-'} "
              f"doc_diags={rep['build']['diagnostics'] or '-'} built={rep['build']['built']}")
