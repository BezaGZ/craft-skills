# [Project] — Instructions for agents

[One or two lines: what the system is and its stack.]

Before working, read `[status path, default docs/status.md]`. Document index:
`docs/README.md`. Area details live in
`.claude/rules/` and procedures in the skills (loaded when they apply).

## 1. Main rule
- **Ask before acting.** Decisions are made by [owner].
- Before creating files, installing dependencies, refactoring or changing structure:
  propose and wait for confirmation.
- If there is more than one reasonable path: 2 or 3 options with costs and a
  recommendation.
- If a decision is bad, say so with arguments before carrying it out.
- Verify before asserting. Without a source or a test, say "not verified".

## 2. Priorities
[Order agreed in the interview. E.g.: security, consistency, visual quality, speed.]

## 3. Language
- Conversation and documentation: [language].
- Code: [agreed language or the existing one].

## 4. Git
- Agents never write to git; the `delivery` skill hands over the commands and [owner]
  runs them.
- [Authorship rules and AI traces.]
- Details in `.claude/rules/git.md`.

## 5. Way of working
- Nothing is built without an agreed scope (Sommerville, 2015, ch. 4).
- Changes with new behavior follow the `cycle` skill (elephant and goldfish).
- Acceptance criteria: [Given / When / Then | EARS].
- Tests: `testing` skill. Security: `security` skill. Data: `data-migration` skill.
- Architecture decisions: ADRs in `[agreed path, default docs/decisions/]`.
- The status file is the current state, not a history.
- If the owner asks to understand something technical: plain explanation first, detail
  only if asked; an example from this project's code or structure; the official source.
  No file is modified while explaining. If it leads to a decision, add it to the BACKLOG
  or propose an ADR.

## 6. Code and structure
- [Agreed structure and its source; per-area rules in `.claude/rules/`, each with its
  verification commands.]
- Names that say what they do; comments only for the why.
- No dead code, no magic numbers (Martin, *Clean Code*, 2008, ch. 17).

## 7. Known traps
[What is easy to get wrong and an agent cannot deduce from the code. Link the project
skill if there is one.]

## 8. Limits
- Always: [what it does without asking].
- Ask first: everything in §1, plus [project-specific, e.g. data format changes].
- Never: [what it must not touch].

## 9. Verification
- [Exact commands to run tests, lint, types and build, copy-ready.]

## 10. Data and security
- No real data outside production; no personal data or secrets in logs.
- Never read: [forbidden paths with real data, if any].
- No new dependency without approval (`.claude/rules/dependencies.md`).
