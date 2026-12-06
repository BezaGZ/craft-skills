---
name: cycle
description: "Work cycle with the Elephant-Goldfish model: context, spec, plan, TDD, review without context, close. Use for tasks that add behavior or touch data, money, permissions or security."
---

# Work cycle

## Sources
- Sommerville, *Software Engineering*, 10th ed. (2015), ch. 4 (requirements engineering).
- Google, *Elephant-Goldfish Model*, github.com/google/elephant-goldfish-model (a Google
  project, "not an officially supported Google product").
- Google, *Engineering Practices*, google.github.io/eng-practices (small changes, code
  review).
- North, D. (2006). *Introducing BDD*, dannorth.net (Given / When / Then).
- Mavin, Wilkinson, Harwood and Novak (2009). *Easy Approach to Requirements Syntax
  (EARS)*. IEEE RE'09, pp. 317-322.
- GitHub, *Spec Kit*, github.com/github/spec-kit (`[NEEDS CLARIFICATION: …]` marker).
- Böckeler, B. (2025). *Understanding Spec-Driven-Development: Kiro, spec-kit, and
  Tessl*. martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html
- Beck, K. *Test-Driven Development: By Example*, Addison-Wesley (2003).
- DORA, *Working in small batches*, dora.dev; DORA, *2025 State of AI-assisted Software
  Development* (dora.dev): AI amplifies the strengths and weaknesses of the existing way
  of working.
- METR (10 Jul 2025). Experienced open-source developers took 19% longer with early-2025
  AI tools while believing they were faster (METR's 24 Feb 2026 update says current tools
  probably do better). Perception is not measurement: hence the cycle log.
- Anthropic, *Best practices for Claude Code*, code.claude.com/docs (give the model a way
  to verify its work; start fresh after repeated failed corrections).
- Claude Code documentation on subagents and skills, code.claude.com/docs.

House rules of the method, with no external source: the four levels, the limit of two
review rounds and of two failed attempts per step, the word "approved", blocking the
plan while questions remain open, and the cycle log.

## Language
Talk to the owner in their language; write documents in the language set in the
project's instructions.

## Who orchestrates
The **main session** runs this skill: it calls each subagent, saves their results and
talks to the owner. Subagents do not receive the conversation, do not call each other and
do not ask the owner: they return results, options and questions.

**Elephant** = `planner`; its context is `context.md`, written by the main session.
**Goldfish** = `goldfish` and `code-reviewer`: they only read what they are pointed to.
Whoever writes does not review their own work. Agent templates in `agents/`.

The main session appends every review's findings to `docs/spec/NNN-topic/review.md`.

**Where the agents live.** In Claude Code they are files in the project's
`.claude/agents/`, copied by `/adopt-method`; if they are missing, stop and suggest
running `/adopt-method` first. In a Claude app chat there is no `.claude/agents/`: launch
each one as a subagent whose prompt is the body of its file in `agents/`, plus the
skills listed in its frontmatter and the fixed message of its step. If the chat has no
subagent tool, say so and stop: a review without context cannot be guaranteed. Offer
instead that the owner opens a new chat with only the fixed message and the files.

**Neither the agents nor the main session write to git.** The `delivery` skill hands over
the commands and the owner runs them.

## 0. Choose the level
| Level | When | Documents | Review |
|---|---|---|---|
| **Urgent** | Production failure that cannot wait | Short note of the problem and the fix | `code-reviewer` on the diff; spec and regression test afterwards |
| **Small** | Text, visual tweak, obvious and contained bug | None | `code-reviewer` on the diff |
| **Intermediate** | New behavior without money, permissions, sensitive data or security | Spec and plan in a single document | One goldfish pass |
| **Full** | Touches money, permissions, sensitive data, security or migrations | `spec.md` and `plan.md` | One per document |

The project's critical areas are defined in its instructions. When in doubt between
levels, intermediate; full whenever a critical area is touched.
At intermediate level, steps 3 and 5 produce one document (spec sections first, plan
sections once no open-question marker remains), reviewed and approved once. Fixed
message at that level: *"Read only `docs/spec/NNN-topic/spec.md` and review the spec and
the plan sections according to your instructions."*

## Before the cycle
- **A bug, a failing test or unexpected behavior:** the `debugging` skill finds the
  cause first; the fix then goes through the level that fits it, and `context.md` (when
  the level has one) links the debug log.
- **A vague idea** (a new product or module whose why or scope is open): the `brainstorm`
  skill produces an approved brief; each of its first cycles starts here, and
  `context.md` links the brief.

## 1. Branch
As defined in the project's `.claude/rules/git.md`. If the project uses branches, the
main session hands over the command to create one.

## 2. Context — main session
Write `docs/spec/NNN-topic/context.md` from `templates/context.md`: the base commit
(output of `git rev-parse HEAD` before any change), the owner's request in their words,
goal, what was agreed
with the owner, constraints, what was ruled out, and which skills apply. Without it the
planner does not start. When calling the planner, the main session gives it the absolute
paths of `templates/spec.md` and `templates/plan.md`, of each skill listed in
`context.md`, and of `adopt-method/architecture.md`.

## 3. Specification — `planner`
`spec.md` from `templates/spec.md`: problem, scope, out of scope, criteria in the
project's format (Given / When / Then or EARS), risks.

In existing code: if the task touches code without reliable tests, the plan starts with
**characterization tests** (`testing` skill; Feathers, 2004, ch. 13).

`goldfish` review, fixed message: *"Read only `docs/spec/NNN-topic/spec.md` and review
it according to your instructions."* Findings go to `review.md`. Two rounds at most;
after that the owner decides.

## Questions, clarifications and pending decisions
- `[NEEDS CLARIFICATION: …]`: in `spec.md`, a doubt that changes what a criterion says
  (including a value that is part of the criterion). Blocks approval of the spec.
- "Pending decision": in `plan.md`, a value or rule a step needs that does not change any
  criterion (a page size, a label, a default). Blocks only the steps that depend on it.
- `docs/questions.md`: the main session records every question it takes to the owner or
  to whoever decides, with its date. When answered, the answer goes into the spec, the
  plan or an ADR, and the row is deleted.
A pending decision answered after the plan was approved: the planner fills in the value,
the owner confirms that single change in one line, and the plan stays approved. If the
answer changes a criterion, follow "Changing an approved spec".

## 4. Approval
The owner replies **"approved"** (or the agreed word in their language). The main
session sets the status to `approved (YYYY-MM-DD)`. Without it, nothing moves forward.
A spec with any `[NEEDS CLARIFICATION: …]` marker cannot be approved: the main session
asks the owner and the planner updates the spec.

## 5. Plan — `planner`
`plan.md` from `templates/plan.md`: reading done, files, small steps, risk table with
its fixed rows, pending decisions, **test list** (`testing` skill), design, new
dependencies, migrations (`data-migration` skill), UI text if any, and the verification
list. If it does not fit in one reviewable change, split it into cycles.

`goldfish` review, fixed message: *"Read only `spec.md` and `plan.md` in
`docs/spec/NNN-topic/` and review the plan according to your instructions."* Approval as
with the spec.

## 6. Build — `developer`
One step at a time. For each test on the list: red, green, refactor. The developer does
one step, runs the affected tests, marks it in `plan.md` and returns. The main session
reports it to the owner and launches the next step, unless there was a deviation or the
owner asked to approve each step. If something unplanned shows up: stop and report.

- **Commit per green step**, if the project chose it (`.claude/rules/git.md`): after each
  green step the main session hands over the commit commands with the `delivery` skill.
  Small commits are easy to review and revert (DORA, small batches).
- **Two failed attempts** on the same step: stop. The planner rewrites or splits the
  step; the owner approves the rewritten step in one line (if it changes the files or
  the tests of the plan, the goldfish reviews the plan again first). Then a new
  `developer` subagent does it with clean context, not the one that failed.

Verification of the whole project runs after the last step.

## 7. Verification
Commands in the "Verification" section of `CLAUDE.md` (or `AGENTS.md`) for the whole
project and in `.claude/rules/` (per area): full test suite, lint, types if the stack
has them, architecture, coverage of the change, report-only checks. Without CI, the main
session runs them locally, in an environment that does not point to production. It also
checks every item of the plan's "Verification" list (UI criteria in a browser, including
a mobile width, if a browser tool is available). It writes the results to
`docs/spec/NNN-topic/verification.md`.

## 8. Review — `code-reviewer`
Fixed message: *"Review the changes from `<base commit>` to the working tree (commits and
uncommitted changes), with `docs/spec/NNN-topic/spec.md`, `plan.md` and
`verification.md` where they exist."* The base commit comes from `context.md`; with
commits per step on the main branch, comparing against the main branch would show
nothing. For urgent and small levels, the main session notes `git rev-parse HEAD` before
the change and sends: *"Review the changes from `<base commit>` to the working tree.
Verification results: <pasted by the main session>."*

On `CHANGES NEEDED`, the developer fixes, step 7 runs again and the review repeats. Two
rounds at most; after that the owner decides.

## 9. Close — `closer`
The main session gives the closer a summary of what was decided and, at urgent and
small levels (no cycle folder), the level, review rounds and findings accepted and
dismissed. The closer updates the project status, the BACKLOG and the roadmap if any,
adds one line to `docs/cycle-log.md`, and proposes an ADR if a decision was made. With
the owner's approval, the main session applies what the closer proposes: moving a rule
to `CLAUDE.md` and moving closed documents to `docs/archive/` (fixing the links to
them). Then the main session uses the `delivery` skill.

Every 5 to 10 cycles, the main session shows the owner the cycle log: levels used,
review rounds, findings dismissed, defects found later. The method is adjusted with
data, not impressions.

## Changing an approved spec
Within a cycle the spec leads the code (house rule; compare "spec-first" in Böckeler,
*Understanding Spec-Driven-Development: Kiro, spec-kit, and Tessl*, martinfowler.com,
2025). A new or changed requirement goes in this order: the planner updates `spec.md`,
its status returns to `draft`, and the main session shows the owner the criteria before
and after. The goldfish reviews the change (a new round count starts) and the owner
approves. Then `plan.md`: steps already done stay marked if the change does not affect
them; otherwise they are unmarked. Only then the code. The code is never changed first.

## Parallel reviewers (optional, full level)
For a large change, the main session can launch several `code-reviewer` instances in
parallel, each with the fixed message plus one focus line (for example project rules,
interface and accessibility, tests). Only the functionality instance writes the criteria
table. The main session merges the results into one report without duplicates. The
merged verdict is `CHANGES NEEDED` if any instance says so. One parallel run counts as
one round (house rule).

## Definition of done
- [ ] Every acceptance criterion has its test and it passes.
- [ ] No "Pending decision" left in the plan.
- [ ] Verification green (or reported, if there is no CI).
- [ ] No `[NEEDS CLARIFICATION: …]` left in the spec.
- [ ] Review verdict `PASS`.
- [ ] Accessibility and UI text per the project's rules, if there is a UI.
- [ ] No secrets, real data or personal data in code or logs.
- [ ] Status, BACKLOG and ADRs up to date.
