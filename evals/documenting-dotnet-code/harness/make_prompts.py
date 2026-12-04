"""Write <run>/agent-prompt.txt for each run folder made by setup_runs.py.

Usage: python3 -I make_prompts.py <out-root> <label>
The prompt is the template of agent-prompt.md with the run's catalogue (name and description of
each skill in <run>/skills/) and the scenario's user message. Reading the skill files to get their
descriptions updates their atime, which trace.py relies on, so the atime of every skill file is
reset to 2000-01-01 at the end.
"""
import glob, os, re, subprocess, sys

root, label = sys.argv[1:3]
here = os.path.dirname(os.path.abspath(__file__))
template = open(os.path.join(here, "agent-prompt.md"), encoding="utf-8").read()
template = template.split("```text\n")[1].split("\n```")[0]
for d in sorted(glob.glob(os.path.join(root, "*-" + label))):
    catalogue = []
    for name in sorted(os.listdir(os.path.join(d, "skills"))):
        text = open(os.path.join(d, "skills", name, "SKILL.md"), encoding="utf-8").read()
        desc = re.search(r"^description:\s*(.*?)(?=\n\w+:|\n---)", text, re.S | re.M).group(1)
        catalogue.append("- %s: %s" % (name, " ".join(desc.split())))
    prompt = (template.replace("<RUN>", d)
              .replace("- <name>: <description>          (one line per skill in the catalogue)",
                       "\n".join(catalogue))
              .replace("<turns[0]>", open(os.path.join(d, "prompt.txt"), encoding="utf-8").read()))
    open(os.path.join(d, "agent-prompt.txt"), "w", encoding="utf-8").write(prompt)
    subprocess.run(["find", os.path.join(d, "skills"), "-type", "f", "-exec",
                    "touch", "-a", "-d", "2000-01-01", "{}", "+"], check=True)
    print(d)
