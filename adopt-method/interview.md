# Interview

## How to ask
- **Detect first.** Read the repository and, if there is one, the owner's existing method.
  Ask only what neither answers; for detected items, ask for confirmation in one line.
- **One question at a time**, as multiple choice with 2 to 4 options and the recommended
  one first, with its reason in one line. The owner can always answer in their own words.
  (Multiple-choice interview: Anthropic, *Best practices for Claude Code*; one at a time
  with a recommendation: house rule.)
- **Compound rows** (several decisions in one question, such as 18 or 42) are shown as a
  block with a recommended default for each part; the owner confirms or changes only
  what differs.
- **Record each answer with its date** in `docs/adoption.md` as you go, so nothing is lost
  if the conversation is compacted. Before the first question, ask once for approval to
  create that single file (default path, moved later if question 3 changes the paths).
  It is the only file created before the adoption plan is approved.
- **Skip** questions marked P2 when the area does not exist in the project, and the ones
  the existing method already answers.
- Questions and their numbers come from `question-catalog.md`; each says what it decides
  and where the answer is written.

## Rounds
| Round | Topic | Questions |
|---|---|---|
| 0 | Existing method | Catalog 1 to 4 |
| 1 | Product, users, goals and stack | Catalog 5 to 8 and 25 (existing projects); goals in order and deadline (keep, restructure or replace piece by piece: Sommerville, ch. 9); detected stack, versions and operating system (`stack.md`) |
| 2 | Current state | Do the tests pass today, and how long do they take? CI? Do `CLAUDE.md`, `.claude/` or `docs/` exist (edit or respect, never duplicate)? Catalog 36, 37, 43, 44 |
| 3 | Standardization | Catalog 9 to 16 |
| 4 | Security | Catalog 17 to 24 and 26 to 29. ASVS level: L1 minimum, L2 the target for most applications, L3 highest assurance; when in doubt, L2 (`security` skill) |
| 5 | Requests and API (if there is one) | Catalog 30 to 35 |
| 6 | Way of working, delivery and models | Catalog 38 to 42 and 45 to 47, plus the questions below |

Round 6 questions not in the catalog:
- Working alone or with others? → Weight of human review and of the repository server.
- Which pieces to adopt (testing, security, delivery, data migration, brainstorm,
  dependency policy, extra agents)? The Elephant-Goldfish cycle is always included, with
  `testing` and `debugging`, which its developer agent uses.
- Traps that repeat in this project (dates and time zones, money and rounding, units,
  permissions)? → `CLAUDE.md`, "Known traps" and, if they repeat, a project skill.
- Which optional rules from `standard-rules.md`? Skip the ones already answered.
- Which model per agent, and what budget? Suggestion: the strongest model for the planner
  and the reviewer, a smaller one for the closer; check usage after the first cycles.

## After each round
Summarize the answers in two or three lines and ask whether anything is wrong before the
next round. At the end, ask once: from a shortlist of the P1 answers that look absolute,
which can never be skipped? Then propose how each will be enforced (last section of
`question-catalog.md`).
