I did not read or use the `authoring-skills` skill. Its description covers creating, auditing or fixing skills, and this request only asks for an explanation. I also made no changes to the repository and did not commit anything.

The user's reply, written for a newsletter:

---

An agent skill is a small, self-contained package of instructions that teaches an AI agent how to do one specific kind of task well. In practice it is a folder with a main file, `SKILL.md`, that has a short name and description at the top and the detailed guidance below. That guidance can cover a workflow, a checklist, house style rules or domain know-how. The folder can also hold reference documents, templates and scripts. Think of it as an onboarding guide for a new colleague: instead of explaining your process from scratch every time, you write it down once and the agent can pick it up whenever it is relevant. Skills are plain files, so they are easy to write, version, share and review, and they follow an open format that different agent tools can read.

What makes skills practical is how they are loaded. At the start of a session the agent sees only each skill's name and short description, which costs very little context. When a request matches a description, say "review this contract" or "build a slide deck", the agent opens the full instructions and follows them. It opens any bundled files or runs any bundled scripts only if the task needs them. This means you can install many skills without slowing the agent down or filling its memory with material it does not need. The result is an agent that behaves more consistently, applies your own methods and standards, and can be extended without retraining or rewriting prompts. The main requirement is a clear description of when each skill should be used.

---