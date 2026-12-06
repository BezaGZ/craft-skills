# Security

## What counts
- A way around the git lock (`adopt-method/templates/git_guard.py`) or the deny rules in
  the settings templates.
- An instruction in a skill that leads Claude to read secrets, real data or forbidden
  paths, to run commands against production, or to write to git outside the optional
  cloud-session rule (`adopt-method/templates/git.md`).
- Anything in a template that would expose personal data or secrets once applied.

The git lock and the deny rules are local aids, not security boundaries; a bypass is
still worth reporting.

## How to report
Use GitHub's private vulnerability reporting: **Security → Report a vulnerability** in
this repository. Please do not open a public issue for it.

Include the Claude Code version, the exact command or prompt, and what happened.
