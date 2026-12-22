# Standard rules

Rules taken from the author's projects; not yet validated across many projects. Some are
built into the skills; the rest are optional and offered in the interview. Each one says
where it is written once chosen.

## Built in (always on)
| Rule | Where it lives |
|---|---|
| The reviewer checks every risk in the plan's table | `cycle/agents/code-reviewer.md` |
| After each step, mark it in the plan and return (at fast pace, intermediate level: marks each step and returns at the end of the run or on a stop; `cycle`, "Pace") | `cycle/agents/developer.md`, `cycle/SKILL.md`, step 6 |
| The status file stays under 40 lines and 4,000 characters, with no history | `cycle/agents/closer.md`, `templates/status.md` |
| Tests use a disposable database, separate from development | `testing/SKILL.md` |
| Every reversible migration's rollback is tested | `data-migration/SKILL.md` |
| No plan while the spec has `[NEEDS CLARIFICATION: …]` | `cycle/agents/planner.md` |
| Review criterion by criterion, with a verdict on the first line | `cycle/agents/code-reviewer.md` |
| A spec change goes spec → plan → code | `cycle/SKILL.md` |
| A change in a critical area is never affected by the pace: full level, as in standard | `cycle/SKILL.md`, "Pace" |

## Optional
| Rule | Why | Source | Written in |
|---|---|---|---|
| Acceptance criteria in EARS instead of Given / When / Then | One sentence per behavior; the IF… THEN pattern forces thinking about errors | Mavin et al., IEEE RE'09 (2009) | `CLAUDE.md`, "Way of working"; format in `cycle/templates/spec.md` |
| Parallel reviewers with one focus each, merged into one report (full level) | Large changes get more attention per area | House rule | `cycle/SKILL.md` |
| A project skill for each recurring trap (dates, money, units) | The rules and checklist load only when needed | House rule | `.claude/skills/<topic>/` (Claude Code; in a chat, upload it to the account) |
| `docs/README.md` indexes every document: what it is and when it is read | A newcomer, person or agent, knows what to read | House rule | `templates/docs-README.md` |
| Fixed verification per area (lint, format, strict types, full suite, dependency audit) | Every cycle is verified the same way | House rule; tools per `stack.md` | Each `.claude/rules/<area>.md` |
| Tests cited in specs by path must exist; a script checks it in verification (cycle step 7) | Documentation never points to deleted tests | House rule (costs a small script) | `.claude/rules/` |
| No references to specs, criteria, tasks or AI tools inside code or comments | Traceability lives in `docs/`; the code stays clean | House rule | `CLAUDE.md`, "Way of working" |
| Forbidden paths: folders with real data are never read (question 24 of `question-catalog.md`) | Reduces the risk of exposing personal or client data | House rule; enforce with `permissions.deny` `Read(...)` rules in `.claude/settings.json` (Claude Code permissions) | `CLAUDE.md`, "Data and security", and settings |
| A private working repository and a clean copy for delivery, without `docs/`, `.claude/` and instructions (question 47 of `question-catalog.md`) | The client receives the product, not the working notes | House rule; mechanism: `export-ignore` with `git archive` (git-scm.com/docs/gitattributes) | `templates/git.md`, "Delivery" |
| Delivered documentation matches the delivered version (tag and commit) | Reduces legal and contractual disputes | House rule | `templates/git.md`, "Delivery" |
