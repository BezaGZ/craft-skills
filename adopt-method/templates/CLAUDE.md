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

## Git
- Agents never write to git; the `delivery` skill hands over the commands and [owner]
  runs them. [Commit per green step | per cycle.] Details in `.claude/rules/git.md`.

## Way of working
- Nothing is built without an agreed scope (Sommerville, 2015, ch. 4). Changes with new
  behavior follow the `cycle` skill.
- Acceptance criteria: [Given / When / Then | EARS]. Values nobody has approved are
  never invented: they are asked (`cycle` skill, "Questions, clarifications and pending
  decisions").
- Explaining something technical: plain explanation first, an example from this project,
  the official source. No file is modified while explaining.

## Verify before asserting
- Before stating how something works, read the file or the official documentation.
  Without a source or a test, say "not verified".
- "Done" means the commands under "Verification" were run in this session and their output was read.

## Known traps
[What is easy to get wrong here. Link the project skill if there is one.]

## Limits
- Always: [what it does without asking].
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
