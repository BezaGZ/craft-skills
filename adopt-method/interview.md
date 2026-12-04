# Interview

Short rounds of 3 to 5 questions. Whatever can be detected in the repository is detected
and only confirmed. Each question states what its answer changes.

## Round 1 — Project and goal
1. What does the system do and who uses it? Users in production, how many, at what hours?
   → Level of caution, change windows, mandatory backup.
2. How important is it to the business, and what do you want to achieve, in order?
   (organize, fix bugs, clean up tests, migrate data, rebuild users, new features…)
   Deadline?
   → Keep, restructure or replace piece by piece (Sommerville, ch. 9), and what is
   postponed.
3. Detected stack: [list]. Correct? Versions? Operating system you work on?
   → Documentation to research (`stack.md`); whether the git lock can use Python.

## Round 2 — Current state
4. Is there CI, a test environment and a backup with a tested restore? Can the local
   configuration point to production?
   → If there is no tested backup, that is the first step before touching data.
5. Do the tests pass today? How long do they take? Real or simulated database?
   → Characterize first or audit the suite (`testing` skill).
6. Sensitive data (personal, money, health) or legal or contractual requirements?
   → OWASP ASVS 5.0 level: L1 minimum; L2 target for most applications; L3 highest
   assurance. Decided by risk; when in doubt, L2 (`security` skill).
7. Do `CLAUDE.md`, `.claude/`, a documentation folder or a decisions folder already exist?
   → They are edited or their paths respected; never duplicated.

## Round 3 — Way of working
(Ask also: is there something that is easy to get wrong in this project, such as dates,
money or units? → `CLAUDE.md` §7 and, if it repeats, a project skill.)
8. Language of the conversation, the code, the documentation and the commits?
9. Is the folder structure kept or should it evolve?
   → If it evolves, options from `architecture.md`.
10. Git: which server (GitHub, GitLab, other)? Branches and pull requests, or directly on
    the main branch? Commit and version format? Are AI traces allowed in commits? Local
    lock? Who deploys?
    → `.claude/rules/git.md`. Agents never write to git in any case.
11. Working alone or with others?
    → Weight of human reviews and of the repository server.
12. Which pieces to adopt? (testing, security, delivery, data migration, dependency
    policy, extra agents). The Elephant-Goldfish cycle is always included.
13. Working practices? Strict TDD or tests after the code; acceptance criteria as Given /
    When / Then (North, 2006) or EARS (Mavin et al., 2009); is there a user interface, and is it multilingual?
    → `CLAUDE.md` §5, spec and plan templates, and definition of done.

## Round 4 — Rules and delivery
14. Is this a client project? Should the delivered repository exclude `docs/`, `.claude/`
    and the instructions? Are there folders with real data that must never be read?
    → Clean delivery copy and forbidden paths in `CLAUDE.md`.
15. Which optional rules from `standard-rules.md` do you want? Show them grouped, with
    the reason and source of each; skip the ones already answered in 13 and 14.
    → `CLAUDE.md` and `.claude/rules/`.
16. Which models per agent, and what budget?
    → Each agent's `model` field. Suggestion: the strongest model for the planner and
    for the reviewer on full-level cycles; measure usage during the first cycles.
