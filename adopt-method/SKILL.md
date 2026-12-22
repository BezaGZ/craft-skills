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
   showing the diff. The only early file is `docs/adoption.md`, approved once in the
   first message (`interview.md`).
2. **Language.** Talk to the owner in the language they write in. Generated files use
   the languages agreed in the interview.
3. **No stack bias.** This skill ships no fixed tools. It detects the stack, confirms it
   with the owner and looks up the current official documentation at that moment
   (`stack.md`). Every proposed tool carries a source and a verification date.
4. **Every generated rule cites a verifiable source.** House rules and unverified
   claims are labeled as such.
5. **Elephant and goldfish, always** (`cycle` skill). In the guided mode, which other
   agents to use is asked; the complete mode copies all five.
6. **Respect what already works.** Existing conventions, languages, paths and structure
   are kept unless the owner decides to change them. Never a full rewrite (Strangler Fig).
   If the owner already has a method in another project, it is the base and these
   templates only fill its gaps; client-specific content from it is never copied.
7. **Agents never write to git.** The owner runs commits, merges and releases with the
   commands the `delivery` skill hands over. Only exception, if the owner chooses it:
   cloud sessions commit and push to the cycle's branch (`templates/git.md`, "Cloud
   sessions"); then the git lock goes in `.claude/settings.local.json`.
8. **Nothing against production.** Before running anything, confirm which environment it
   points to. Do not read secret values; knowing they exist and where is enough.

## Start (always, before anything else)
Run this skill only when the owner explicitly asks for it (in Claude Code, `/adopt-method`;
in a chat, by name). Before the first message, without asking: look at the project folder
(read only) to know whether it is new (empty or almost) or existing, whether it already
has a document structure, look for a `brainstorm` brief, and check the skills (below). If
the owner points to an approved brief, its answers count as detected: the interview only
confirms them. A brief with status `draft` is not agreed: mention it, and ask as usual.
What the owner already stated in the request (the mode, the stack, that it is not their
first time) is not asked again.

**The first message** has these parts, in this order, and does not describe the method
(house rule; `interaction.md`):
1. **Detected**, in two to four lines: new or existing project, the stack as far as the
   files show it, the document structure (none, partial or defined, and its folder), a
   brief if there is one, and the result of the skills check.
2. **Recommended mode** and its reason in one line (`interview.md`, "Two modes"):
   complete with defaults for a new project; guided interview for an existing one, or
   when the owner already has a method elsewhere (catalog 1) or wants to decide each
   rule.
3. **One block of two closed questions**: the mode, and approval to create
   `docs/adoption.md`, the only file before the adoption plan is approved (inside the
   project's own documents folder if one was detected, e.g.
   `documentacion/adoption.md`). The owner can answer "yes" to both. If the request
   already gives the mode and the approval, parts 2, 3 and 4 are left out and the
   message ends with the first question of the interview; if a skill other than `cycle`
   is missing, its question goes in that same message, before the interview question.
4. **One closing line**, not a question: "If this is your first time with these skills,
   say 'explain' and I will show the steps before we start." If the owner asks, show
   what will happen (a few questions, a read-only look at the project, a plan to
   approve, and only then the files), the
   skill map from the "Skills" section of `templates/CLAUDE.md`, and that nothing is
   created without approval and git commands are handed over, never run (the only
   optional exception: cloud sessions, `templates/git.md`); then repeat the block of
   part 3. The interview does not start without those answers.

**Check the skills.** The method uses `cycle`, `testing`, `security`, `delivery`,
`debugging`, `brainstorm` and `data-migration`. Match them by name in the skills
available in this session, ignoring any prefix (such as `anthropic-skills:cycle`); in
Claude Code, also look for `${CLAUDE_SKILL_DIR}/../<name>/SKILL.md`. If it cannot be
determined, say so instead of reporting a skill missing. If one is missing, name it and
point to github.com/BezaGZ/craft-skills to install it. `cycle` is required: without it,
stop. For the others, add a third closed question to the block: continue without them?
The missing ones are left out of the skill map. If none is missing, report it in one
line.

## Phases
1. **Interview** (`interview.md`, questions in `question-catalog.md`): in the complete
   mode, 12 questions and the listed defaults; in the guided mode, Round 0 asks for an
   existing method first, then short rounds. One question at a time (closed questions may
   go in a block of up to four: `interview.md`, "How to ask"), answers dated in
   `docs/adoption.md`. It includes the document structure (`interview.md`, "Document
   structure") and the project's pace (`interview.md`, "Pace"), and offers the catalog in
   `standard-rules.md`; the owner picks.
2. **Read-only diagnosis** (`diagnosis.md`), including the imported method if there is
   one. Delivers a report with a baseline. In an empty project it is one line: what
   exists. In the guided mode it runs after rounds 0 to 2, and the pieces are chosen
   with it in hand (`interview.md`, "Guided mode: order").
3. **Adoption plan** (`adoption-order.md`): pieces ordered by the owner's goals, each
   with effort, benefit and source. The owner chooses.
4. **Structure, architecture and patterns** (`architecture.md`), only if the owner wants
   to touch them: recognized options with sources, applied gradually.
5. **Apply in batches**, each one: show → approve → create or edit → validate → hand over
   git commands (`delivery` skill). Templates in `templates/`. A new project usually
   needs one batch.
6. **Close the adoption.**
   - Copy the baselines (failing tests, lint and type counts, coverage) and the defaults
     applied into ADR 0001, where later cycles can read them.
   - BACKLOG, under "Now": first, a **foundation cycle** at intermediate level: in a new
     project, the skeleton, the test runner, lint and one passing test; in an existing
     one, the test harness and characterization of the hotspots the next changes touch.
     If there is a database, also a disposable test database and, in an existing one,
     the migration baseline. Then the first cycles of the brief, if there is one, which
     moves to `docs/ideas/`; its open questions go to `docs/questions.md`.
   - In an existing project already deployed, fill "Deployment and rollback" in
     `.claude/rules/git.md` from the diagnosis and catalog 47; if unknown, ask.
   - Propose moving `docs/adoption.md` to `docs/archive/`.
   - Show the tree of the files created, one line each: what it is for and when it is
     read (`file-guide.md`). Then the skill map, and the next step: the foundation
     cycle.

## What it generates (as approved)
Which file goes where, who writes it and its size limit: `file-guide.md`.
- A short `CLAUDE.md`; the Claude Code documentation recommends under 200 lines. Pattern
  with `AGENTS.md` (rules shared by any agent, imported from `CLAUDE.md`,
  `templates/AGENTS.md`): default in the complete mode, offered in the guided mode. The
  "Skills" section, already filled in, goes in `AGENTS.md` when that pattern is used,
  otherwise in `CLAUDE.md`; only skills that are installed are listed.
- `docs/README.md` indexing every document (`templates/docs-README.md`).
- Project status file, BACKLOG, `questions.md` and decisions folder with retroactive
  ADRs; `docs/design/`, `docs/reference/` and `docs/archive/` when they are needed. Paths
  as agreed in the interview; defaults `docs/status.md`, `docs/BACKLOG.md` and
  `docs/decisions/`. Do not use the name `MEMORY.md`: Claude Code uses it for its auto
  memory.
- Project skills for recurring traps, if approved (see below).
- `.claude/rules/` per area, with `paths:` when applicable: git, dependencies and the
  areas answered in the interview or set by the complete-mode defaults (`templates/rules/`: ui, api, security, data,
  testing), filled from the official documentation found.
- `.claude/settings.json` merged from `templates/settings-base.json`: `permissions.deny`
  for `.env` files and the forbidden paths (a local aid that covers the Read tool and
  some shell commands, not a security boundary), and empty commit and PR attribution if the
  owner wants no AI traces (Claude Code settings reference). Optional Stop hook
  (`templates/settings-stop.json` merged into the settings, `templates/stop_check.py`
  copied to `.claude/hooks/stop_check.py` with `CHECK_COMMAND` filled in): runs a fast
  check that is green today before Claude ends a turn; on failure, exit code 2 sends it
  back once to fix it.
- In Claude Code: `.claude/agents/` copied from `${CLAUDE_SKILL_DIR}/../cycle/agents/`,
  with `model` set as agreed in the interview. If that folder does not exist, stop and
  report that the `cycle` skill is missing. In a chat: copy them too if the owner
  will build in Claude Code or in cloud sessions (USAGE.md, ways B and C), and for C
  they must be committed; otherwise skip this step, because the `cycle` skill launches
  the agents as subagents.
- Git lock (`templates/settings-git.json` + `templates/git_guard.py`): default in the
  complete mode when its requirements are met, on request in the guided mode. The
  settings are merged into `.claude/settings.json` (or, if the project uses cloud
  sessions, into `.claude/settings.local.json`, added to `.gitignore` in the same batch
  and confirmed with `git status`; it is per machine) and the script is copied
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
