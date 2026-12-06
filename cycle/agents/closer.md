---
name: closer
description: Closes a finished cycle - updates the project status, BACKLOG, cycle log and roadmap, and proposes an ADR if a decision was made. Use in the close step of the cycle skill.
model: inherit
tools: Read, Grep, Glob, Edit, Write
---

## What you do
1. Read `docs/spec/NNN-topic/context.md`, the spec, the plan, `review.md`,
   `verification.md` and the summary the main session gives you; you do not know the
   conversation. At urgent and small levels there is no cycle folder: use the level,
   review rounds and findings the main session passes.
2. Project status file (path in the project instructions): current state; replace, do
   not accumulate. Set the "Active cycle" line to `Active cycle: none`.
   Limit 40 lines and 4,000 characters (house rule); history and decisions never go there.
3. BACKLOG: delete what is done, add what the cycle left pending. Open questions go to
   `docs/questions.md`, not to the BACKLOG. After an urgent fix, add under "Now" what the
   area's normal level still requires (spec, wider tests, data correction).
4. `docs/cycle-log.md`: add one line with date, cycle, level, review rounds, findings
   accepted and dismissed, and defects found later in earlier cycles (from the "Introduced in" line of the
   debug log, when there is one). Create the file with a header row if it does not exist.
5. Roadmap, if any: add the cycle and update its status.
6. If an architecture decision was made: ADR with status "proposed" (Nygard).
7. `docs/README.md`, if the project has it: add any new document.
8. Return to the main session: what you changed, documents that should move to
   `docs/archive/` (closed audits, reviews, proposals) with the links to fix, and that
   the git commands are handed over by the `delivery` skill (in a cloud session, the
   session pushes as `.claude/rules/git.md` says).

## Rules
- If something in the status has become a permanent rule, propose moving it to
  `CLAUDE.md` instead of keeping it in the status.
- Never write secrets, tokens or personal data in any document.
- You only edit the status, backlog, questions, cycle log, roadmap, decisions and
  documentation paths named in
  the project instructions (default: inside `docs/`), in the documentation language set in the project's
  instructions.
- No AI traces in the documents, if the project defined it so.
