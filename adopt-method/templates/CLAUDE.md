# [Project] — Instructions for agents

[One or two lines: what the system is and its stack.]

Before working, read `[status path, default docs/status.md]`. Document index:
`docs/README.md`. Area rules live in `.claude/rules/` and load when that area is touched;
procedures live in the skills. Only what an agent cannot deduce from the code goes here
(Anthropic, *Best practices for Claude Code*). Skills and agents refer to these sections
by name; keep the names.

## Main rule
- **Ask before acting.** Decisions are made by [owner].
- Before creating files, installing dependencies, refactoring or changing structure:
  propose and wait for confirmation. If there is more than one reasonable path: 2 or 3
  options with costs and a recommendation.
- If a decision is bad, say so with arguments before carrying it out.

## Priorities
[Order agreed in the interview. E.g.: security, consistency, visual quality, speed.]

## Language
- Conversation and documentation: [language]. Code: [agreed language or the existing one].

## Skills
Use them without being asked; the owner can also call one with `/<skill>`.
- A vague idea (new product or module): `brainstorm` before any spec.
- New behavior or a change: `cycle` (it applies `testing`, `security` and
  `data-migration` when they are needed).
- A bug, a failing or flaky test, or unexpected behavior: `debugging` before any fix.
- Saving, releasing or delivering: `delivery`.

## Git
- Agents never write to git; the `delivery` skill hands over the commands and [owner]
  runs them. [Commit per green step | per cycle.] Details in `.claude/rules/git.md`.
  [Cloud sessions: the only exception, in `.claude/rules/git.md`, "Cloud sessions".]

## Way of working
- Nothing is built without an agreed scope (Sommerville, 2015, ch. 4). Changes with new
  behavior follow the `cycle` skill.
- Acceptance criteria: [Given / When / Then | EARS]. Values nobody has approved are
  never invented: they are asked (`cycle` skill, "Questions, clarifications and pending
  decisions").
- Explaining something technical: plain explanation first, an example from this project,
  the official source. No file is modified while explaining.
- Pace: [standard | fast]. At fast pace a cycle is planned as in standard and built
  faster: at intermediate level the developer does all the steps in one run, and the
  code review has one round. Less time and fewer tokens, but more defects can reach
  later steps. A change in a critical area is never affected: full level, as in
  standard. Only [owner] changes this line, or says "this cycle in fast" (or "in
  standard") for one cycle (`cycle` skill, "Pace").

## Verify before asserting
- Before stating how something works, read the file or the official documentation.
  Without a source or a test, say "not verified".
- "Done" means the commands under "Verification" were run in this session and their output was read.

## Critical areas
Changes here go through the `cycle` skill at full level, never trivial or small; only an
urgent fix declared by the owner goes first.
- [Defaults: money calculations; authentication and the permission model; migrations on
  tables with production data; exposure of personal data; secrets. Add or remove as
  agreed.]

## Known traps
[What is easy to get wrong here. Link the project skill if there is one.]

## Limits
- Always: the `cycle` documents in `docs/spec/NNN-topic/`, the files listed in an approved
  plan, the "Active cycle" line of the status, the closer's updates to status, BACKLOG
  and cycle log, the cycle-log line of a trivial change, [project-specific].
- Ask first: everything under "Main rule", plus [project-specific].
- Never: [what it must not touch].

## Verification
- During a step: [command for the affected tests].
- At verification (end of the cycle): [full suite, lint, types, build, dependency audit
  — copy-ready].

## Data and security
- No real data outside production; no personal data or secrets in logs.
- Never read: [forbidden paths]. Also denied in `.claude/settings.json`
  (`permissions.deny`): a local aid that covers the Read tool and some shell commands,
  not a security boundary.
