# Interview

## Two modes
Asked in the first message, with the recommended one first (`SKILL.md`, "Start").

| Mode | For | What is asked |
|---|---|---|
| **Complete with defaults** | New projects | The 12 questions below; everything else takes the defaults below |
| **Guided interview** | Existing projects, an existing method found (catalog 1), or an owner who wants to decide each rule | The rounds below, one question at a time (closed questions may go in a block of up to four: "How to ask") |

The owner can switch to guided at any point. Every default applied is written in
`docs/adoption.md`, so it can be changed later.

### Complete mode: the 12 questions
Same procedure as below (detect first, one at a time, recommended option first). Numbers
below are the order of asking; "catalog N" refers to `question-catalog.md`.
1. Catalog 1: an existing method elsewhere? If yes, recommend the guided mode.
2. Who decides (owner) and catalog 6: what the project does and for whom, in one line.
3. Catalog 5: priorities, in order.
4. Catalog 14: languages of conversation, documents, code and commits; folder names in
   English (`docs/design/`) or in the owner's language (`docs/diseno/`). The document
   structure proposal ("Document structure" below) then goes in the same message as
   question 5, with its own closed question ("Structure: yes / change rows"), as a block
   with it; it does not count among the 12. That holds only when question 5 is a
   confirmation of the detected stack. If question 5 is open (what will the stack be),
   or is not asked (the stack was already stated), the proposal goes alone with that
   closed question in the next message, before question 6.
5. Stack: confirm what was detected, or ask what it will be (`stack.md`).
6. Does the project have a database? Decides whether data rules and `data-migration`
   are set up.
7. Catalog 17: data sensitivity, which sets the ASVS level (default L2), and the
   critical areas (defaults in the "Critical areas" section of `templates/CLAUDE.md`).
8. Catalog 24: real data, forbidden paths, personal data in logs.
9. Catalog 41: verification commands, proposed from the stack's official documentation
   and confirmed.
10. Catalog 42: git flow, commit format, commit per green step or per cycle, AI traces,
    and whether cloud sessions will build (USAGE.md, way C). Catalog 42 is one compound
    row and counts as one closed question; catalog 48, the pace, is a separate closed
    question in the same message, after it ("Pace" below). The pace question does not
    count among the 12.
11. Catalog 47: is it delivered to a client as a clean copy?
12. From the answers above, a shortlist: which rules can never be skipped? They go to
    "Rules that never break" in `AGENTS.md` (last section of `question-catalog.md`).

### Complete mode: defaults
Rule placeholders that no question answered are never invented: each becomes an entry in
`docs/questions.md` and is asked when that area is first touched.

| Topic | Default | Source |
|---|---|---|
| Instructions | `AGENTS.md` with the skill map and the named sections; `CLAUDE.md` with `@AGENTS.md` and Claude-specific lines | `templates/AGENTS.md`, `templates/CLAUDE.md` |
| Documents | The structure the owner confirmed ("Document structure"): `docs/README.md`, status, BACKLOG, `decisions/` with ADR 0001 at the start; the other folders and files of `file-guide.md` when first needed | `file-guide.md` |
| Rules | `templates/git.md` and `templates/dependencies.md`; testing and security from `templates/rules/`; ui and api if the stack has them; data if there is a database | `templates/` |
| Agents | All five copied: planner, goldfish, developer, code-reviewer, closer | `cycle` skill |
| Settings | Deny rules for `.env` and forbidden paths; empty attribution if no AI traces; git lock if `python3` and Claude Code v2.1.295 or later are available, otherwise offered; with cloud sessions it goes in `.claude/settings.local.json` | `templates/settings-*.json`; Claude Code settings documentation |
| Stop hook | Offered once the lint and type checks are green | `templates/stop_check.py` |
| Testing | TDD for new code; characterization tests first in existing code; real disposable test database; the never-reduced tests | `testing` skill |
| Criteria | Given / When / Then | North (2006) |
| Coverage | Coverage of the change, no fixed global threshold | Google Testing Blog (2020) |
| Lint and types | Zero in a new project; in an existing one, a baseline that only goes down | Catalog 43 (house rule); `adoption-order.md` |
| Optional rules | On: document index, fixed verification per area, no references to specs or AI tools in code, forbidden paths. Off: EARS, parallel reviewers, cited-tests script, project skills for traps (proposed when a trap repeats). Clean copy and matching delivered documentation only if question 11 says so | `standard-rules.md` |
| Models | Every agent inherits the session's model | Claude Code subagents documentation |

## How to ask
- **Detect first.** Read the repository and, if there is one, the owner's existing method.
  Ask only what neither answers; for detected items, ask for confirmation in one line.
- **One question at a time**, as multiple choice with 2 to 4 options and the recommended
  one first, with its reason in one line. The owner can always answer in their own words.
  (Multiple-choice interview: Anthropic, *Best practices for Claude Code*; one at a time
  with a recommendation: house rule.)
- **Exception: a block of closed questions.** Closed questions that do not depend on
  each other may go together, up to four in one message, each with its recommended
  option first; the owner answers "yes" to take every recommendation or changes only
  what differs. Open questions always go alone (house rule).
- **Decide, recommend or ask** by who knows the answer and what a mistake costs:
  `interaction.md`, "Ask or recommend" and "When to stop asking".
- **Compound rows** (several decisions in one question, such as catalog 18 or 42) are shown as a
  block with a recommended default for each part; the owner confirms or changes only
  what differs.
- **Record each answer with its date** in `docs/adoption.md` as you go, so nothing is lost
  if the conversation is compacted. The first message asks once for approval to
  create that single file. Path: `docs/adoption.md`, or inside the project's own
  documents folder when one was detected (e.g. `documentacion/adoption.md`); moved later
  if catalog 3 or the folder-name answer changes the paths.
  It is the only file created before the adoption plan is approved.
- **Skip** questions marked P2 when the area does not exist in the project, and the ones
  the existing method already answers.
- Questions and their numbers come from `question-catalog.md`; each says what it decides
  and where the answer is written.

## Pace
Catalog 48. One closed question with two options, the recommended one first and its
reason in one line taken from the answers already given:

| Option | What it means | Recommend when |
|---|---|---|
| **Standard** | The developer does one step of the plan per run, and the code review has up to two rounds | By default; always when the project has users in production, or handles money, personal data or permissions in most of its changes |
| **Fast** | Plan as in standard, build faster: same questions, spec, plan, goldfish review and approval; then the developer does all the steps in one run and the code review has one round | The project is a prototype or lower risk: no users in production yet, and a mistake is cheap to correct |

Say both sides in the question, without figures: at fast pace a cycle uses fewer tokens
and less time because the developer runs once and there is one code-review round, but
more defects can reach later steps. Also say what the choice does not change: the
planning (fixing a requirements problem after the system is built usually costs much more
than fixing a coding error: Sommerville, 2015, ch. 4, requirements validation), a change
that touches a critical area (never affected: full level, as in standard), the owner's
approval with "approved", and that agents never write to git. And that it is not final:
the owner can change the line at any time, or say "this cycle in fast" (or "in standard")
for one cycle.

The answer is written as the line `Pace: standard` or `Pace: fast` under "Way of working"
in the project's instructions (`templates/CLAUDE.md`). An imported method that already
sets a pace keeps its value: confirm it in one line instead of asking. If the owner says
"you decide", write `Pace: standard`. (Criticality as a factor for how much discipline
fits: Boehm and Turner, *Balancing Agility and Discipline*, 2003; the two paces and their
contents are house rules, not yet measured.)

## Document structure
Detected before the first message and in the diagnosis (`diagnosis.md`, "Documentation");
proposed in the complete mode after question 4, in the message of question 5 when that
is a confirmation (alone, before question 6, when question 5 is open or not asked), and
in the guided mode with catalog 46.
It always ends with its own closed question, "Structure: yes / change rows"; the answer
to another question never confirms it.
Nothing is created, moved or renamed here: the result goes into the adoption plan.

- **No structure** (no documents folder; a repository `README.md` alone, or loose files
  with no order, count as none): propose the one in
  `file-guide.md` in a single message, as a table with one row per folder or file
  created at the start: what it is for, and why it goes there with its source
  (`file-guide.md`, "Why this structure"). Below it, in one line, the folders that
  appear later, when first needed. Folder names in the language agreed in catalog 14.
  The owner confirms or changes rows.
- **A structure exists** (the project's own, or the imported method's, catalog 3): show a
  mapping table: each existing document or folder, the role of `file-guide.md` it
  already covers, and "keep". Then only the roles nothing covers, each with its reason
  and source, as proposals. Existing names and paths are kept (fixed rule 6); a move or
  a rename is proposed only when two documents hold the same thing, and the owner
  decides.
- **Partly** (a documents folder that covers some roles of `file-guide.md` and not
  others, or has no index): both steps, mapping first.

A reason without a verifiable source is labeled a house rule (fixed rule 4).

## Guided mode: order
1. Rounds 0 to 2 below.
2. The read-only diagnosis (`diagnosis.md`).
3. **Which pieces to adopt**, with the diagnosis in hand: testing, security, delivery,
   data migration, brainstorm, dependency policy, standardization, the `AGENTS.md`
   pattern, the git lock, the Stop hook, extra agents. The Elephant-Goldfish cycle is
   always included, with `testing` and `debugging`, which its developer agent uses.
4. Rounds 3 to 6, only the questions of the chosen pieces (table below). The rest go to
   `docs/questions.md` and are asked when that area is first touched.

| Piece | Catalog questions |
|---|---|
| Always, whatever the pieces | 14 (languages), 39 (criteria format), 40 (fixed risk rows), 41 (verification), 42 (git), 46 (documents), 48 (pace), and the round 6 questions: working alone or with others, recurring traps, optional rules, critical areas, models |
| Testing (always included) | 37, 38, 43, 44 |
| Standardization | 9 to 13, 15, 16 |
| Security | 17 to 25, 27 to 29 |
| API, if there is one | 30 to 35, 45 |
| Data migration | 36 (and 37 if not asked) |
| Dependency policy | 26 |
| Delivery | 47 |

## Rounds
| Round | Topic | Questions |
|---|---|---|
| 0 | Existing method | Catalog 1; 2 to 4 only if the answer is yes |
| 1 | Product, users, goals and stack | Catalog 5 to 8 and 25 (existing projects); goals in order and deadline (keep, restructure or replace piece by piece: Sommerville, ch. 9); detected stack, versions and operating system (`stack.md`) |
| 2 | Current state | Do the tests pass today, and how long do they take? CI? Do `CLAUDE.md`, `.claude/` or `docs/` exist (edit or respect, never duplicate)? Catalog 36, 37, 43, 44 |
| 3 | Standardization | Catalog 9 to 16 |
| 4 | Security | Catalog 17 to 24 and 26 to 29. ASVS level: L1 minimum, L2 the target for most applications, L3 highest assurance; when in doubt, L2 (`security` skill) |
| 5 | Requests and API (if there is one) | Catalog 30 to 35 |
| 6 | Way of working, delivery and models | Catalog 38 to 42, 45 to 47 and 48 (pace, after the critical areas are confirmed), plus the questions below |

Round 6 questions not in the catalog:
- Working alone or with others? → Weight of human review and of the repository server.
- Traps that repeat in this project (dates and time zones, money and rounding, units,
  permissions)? → `CLAUDE.md`, "Known traps" and, if they repeat, a project skill.
- Critical areas: confirm or change the defaults (`templates/CLAUDE.md`, "Critical
  areas").
- Which optional rules from `standard-rules.md`? Skip the ones already answered.
- Which model per agent? Default: every agent uses the session's model (`model: inherit`).
  The owner can pick another one per agent.

## After each round
Summarize the answers in two or three lines and ask whether anything is wrong before the
next round. At the end, ask once: from a shortlist of the P1 answers that look absolute,
which can never be skipped? Then propose how each will be enforced (last section of
`question-catalog.md`).
