---
name: adopt-method
description: "Adopts the working method in a new or existing project on any stack: interview, read-only diagnosis, staged plan and, with approval, the method's files."
disable-model-invocation: true
---

# Adopt the method in a project

## Sources
- Feathers, *Working Effectively with Legacy Code* (2004), ch. 4 (seams) and 13.
- Tornhill, *Your Code as a Crime Scene*, 2nd ed. (2024).
- Fowler, *Strangler Fig* (martinfowler.com, rev. 2024).
- Sommerville, *Software Engineering*, 10th ed. (2015), ch. 9 "Software Evolution".
- Claude Code documentation on skills, subagents, hooks, memory and permissions
  (code.claude.com/docs).

## Fixed rules
1. **Ask before acting.** Nothing is created, edited or deleted without first showing
   what and why, and without the owner's approval. Never overwrite a file without
   showing the diff.
2. **Language.** Talk to the owner in the language they write in. Generated files use
   the languages agreed in the interview.
3. **No stack bias.** This skill ships no fixed tools. It detects the stack, confirms it
   with the owner and looks up the current official documentation at that moment
   (`stack.md`). Every proposed tool carries a source and a verification date.
4. **Every generated rule cites a verifiable source.** House rules and unverified
   claims are labeled as such.
5. **Elephant and goldfish, always** (`cycle` skill). Which other agents to use is asked.
6. **Respect what already works.** Existing conventions, languages, paths and structure
   are kept unless the owner decides to change them. Never a full rewrite (Strangler Fig).
7. **Agents never write to git.** The owner runs commits, merges and releases with the
   commands the `delivery` skill hands over.
8. **Nothing against production.** Before running anything, confirm which environment it
   points to. Do not read secret values; knowing they exist and where is enough.

## Phases
1. **Interview** (`interview.md`): 3 or 4 short rounds, not everything at once. It
   offers the catalog in `standard-rules.md`; the owner picks.
2. **Read-only diagnosis** (`diagnosis.md`). Delivers a report with a baseline.
3. **Adoption plan** (`adoption-order.md`): pieces ordered by the owner's goals, each
   with effort, benefit and source. The owner chooses.
4. **Structure, architecture and patterns** (`architecture.md`), only if the owner wants
   to touch them: recognized options with sources, applied gradually.
5. **Apply in batches**, each one: show → approve → create or edit → validate → hand over
   git commands (`delivery` skill). Templates in `templates/`.

## What it generates (as approved)
- A short `CLAUDE.md`; the Claude Code documentation recommends under 200 lines.
  `AGENTS.md` only if the project also uses other agents besides Claude Code.
- `docs/README.md` indexing every document (`templates/docs-README.md`), if chosen.
- Project status file, BACKLOG and decisions folder with retroactive ADRs. Paths as
  agreed in the interview; defaults `docs/status.md`, `docs/BACKLOG.md` and
  `docs/decisions/`. Do not use the name `MEMORY.md`: Claude Code uses it for its auto
  memory.
- Project skills for recurring traps, if approved (see below).
- `.claude/rules/` per area, with `paths:` when applicable: git, dependencies and one per
  part of the stack, written from the official documentation found.
- In Claude Code: `.claude/agents/` copied from `${CLAUDE_SKILL_DIR}/../cycle/agents/`,
  with `model` set as agreed in the interview. If that folder does not exist, stop and
  report that the `cycle` skill is missing. In a claude.ai chat, skip this step: the
  `cycle` skill launches the agents as subagents.
- Git lock (`templates/settings-git.json` + `templates/git_guard.py`) if the owner asks
  for it: the settings are merged into `.claude/settings.json` and the script is copied
  to `.claude/hooks/git_guard.py`. Requires `python3` and Claude Code v2.1.295 or
  later (`onFailure`). Mandatory warning: it is a local aid that only covers the Bash tool, not a security boundary;
  the real barrier is branch protection on the server.

## Project skills for recurring traps
If the diagnosis finds a trap that repeats (dates and time zones, money and rounding,
units, permissions), propose a small project skill in `.claude/skills/<topic>/SKILL.md`
with its rules and a review checklist, and a description that says when to use it.
Only with the owner's approval.

## After each batch
- Summary of what was created and edited, with the source of each rule.
- What was left out and why, noted in the BACKLOG.
- What else is worth considering (security, data, operations, team, cost).
