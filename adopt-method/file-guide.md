# Which files, where, and how big

Default paths; if the owner's existing method uses others, keep those. Limits are house
rules, except where a source is given. A limit counts characters as well as lines: a
50-line file with 3,000-character lines is not short.

| File | Purpose | Written by | Read / updated | Limit | Created |
|---|---|---|---|---|---|
| `CLAUDE.md` | Entry for Claude Code. With `AGENTS.md`: `@AGENTS.md` plus 3 to 5 lines | Owner, on proposal | Every session | Under 200 lines (Claude Code memory docs); only what the model cannot deduce from the code | Start |
| `AGENTS.md` | Rules that never break, first reading, the named sections of `CLAUDE.md` (Verification and the rest). Claude Code (v2.1.277 or later) reads it natively only if there is no `CLAUDE.md` or `CLAUDE.local.md` | Owner, on proposal | Every session | About 80 lines | Start: default in the complete mode; in the guided mode, if the owner prefers this pattern |
| `.claude/rules/<area>.md` with `paths:` | Area detail: ui, api, security, data, testing, git, dependencies, architecture (no template: written from `architecture.md`) | Owner; agent proposes | Only when that area is touched | About 150 lines each | Start: git and the areas answered in the interview or set by the complete-mode defaults; the rest when they appear |
| `README.md` (repository) | Setup, configuration, commands, deployment. Delivered to the client | Developer | When setup or deployment changes | No limit | Start |
| `docs/README.md` | Index: what each document is and when it is read | Closer | When a document is added | One line per document | Start |
| `docs/status.md` | Where work stopped, what waits for the owner, next step. No cycle history, no detailed decisions | Closer; the main session keeps the "Active cycle" line | Start and end of each session | 40 lines and 4,000 characters | Start |
| `docs/BACKLOG.md` | Prioritized pending work. Done items are deleted; questions and decisions go elsewhere | Closer; owner prioritizes | When planning and closing a cycle | About 200 lines | Start |
| `docs/questions.md` | Open questions for the client or whoever decides, with date and answer (`cycle` skill, "Questions, clarifications and pending decisions") | Main session | When they arise and are answered | About 100 lines; answered ones move to a spec or an ADR | With the first question |
| `docs/decisions/NNNN-topic.md` | ADRs, one decision per file (Nygard, 2011) | Agent proposes; owner accepts | Before changing what they decided | One page | Start, with ADR 0001 (method and stack) |
| `docs/spec/NNN-topic/` | `context.md`, `spec.md`, `plan.md`, `verification.md`, `review.md` | Main session and planner | During that cycle | Spec one page; plan about 10 steps, else split | First cycle |
| `docs/ideas/NNN-topic.md` | Briefs from the `brainstorm` skill: why, success, appetite, approach, first cycles | Main session; owner approves | Before starting the cycles it lists | One to three pages | When an idea is explored |
| `docs/debug/YYYY-MM-DD-topic.md` | Debug log: observations, hypotheses, cause, fix (`debugging` skill) | Main session (the developer returns its findings) | While debugging; linked from the cycle's context | One per bug | When a bug is investigated, with one approval |
| `docs/cycle-log.md` | One line per cycle: level, review rounds, findings accepted and dismissed, defects found later | Closer; the main session at trivial level | At each close; reviewed after 5 to 10 cycles | One line per cycle | First cycle |
| `docs/design/` | Data design, design system, permission matrix, threat model | Owner and planner | Before touching that area; updated in the same cycle | One source per topic | Before the first migration or screen |
| `docs/reference/` | Client source documents; read only | Owner | When writing a spec | No limit | If there is a client |
| `docs/archive/` | Closed audits, reviews and proposals | Closer proposes; main session moves them with the owner's approval | Not by default | No limit | When the first document closes |
| `docs/adoption.md` | Interview answers and diagnosis | Main session | During the adoption | No limit; main session moves it to `docs/archive/` when adoption ends | Before the first interview question, with one approval |
| `.claude/settings.json` | Deny rules (git, forbidden paths), commit and PR attribution, hooks | Owner | Rarely | Minimal | Start |
| `.claude/agents/` | planner, goldfish, developer, code-reviewer, closer | Copied by `adopt-method` | When the method changes | As shipped | Start (Claude Code) |
| `.claude/skills/<topic>/` | Recurring traps or the project's own versions of the skills | Owner approves | When loaded | One trap per skill | Later, when something repeats |
