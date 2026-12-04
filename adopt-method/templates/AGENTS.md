# [Project] — Rules for agents

Optional pattern, offered in the interview: rules shared by any coding agent live here,
and `CLAUDE.md` holds `@AGENTS.md` plus 3 to 5 Claude-specific lines. Claude Code reads
`CLAUDE.md`; the `@` import brings this file in (Claude Code memory documentation).
About 80 lines.

With this pattern, the named sections of `templates/CLAUDE.md` (Main rule, Priorities,
Language, Git, Way of working, Verify before asserting, Known traps, Limits, Verification, Data and
security) live here instead, with the same names, because the skills refer to them by
name. `CLAUDE.md` keeps only `@AGENTS.md` and Claude-specific lines. If an imported
method uses other section names, add the name the skills expect next to its own
heading, e.g. `## Checks (Verification)`.

## Rules that never break
1. [Rule] — enforced by [deny rule | hook | test].
2. 
3. 

## First reading
1. `[status path]`
2. `.claude/rules/<area>.md` for the area being touched.

## Verification
- During a step: [command for the affected tests].
- At verification (end of the cycle): [full suite, lint, types, build, audit].

[Remaining named sections from `templates/CLAUDE.md`.]
