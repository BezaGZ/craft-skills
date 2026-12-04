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
- DORA, *Working in small batches*, dora.dev.
- Claude Code documentation on subagents and skills, code.claude.com/docs.

House rules of the method, with no external source: the four levels, the limit of two
review rounds, the word "approved" and blocking the plan while questions remain open.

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

The project's critical areas are defined in its instructions. When in doubt, go up a level.
At intermediate level, steps 3 and 5 produce one document (spec sections first, plan
sections once no open-question marker remains), reviewed and approved once. Fixed
message at that level: *"Read only `docs/spec/NNN-topic/spec.md` and review the spec and
the plan sections according to your instructions."*

## 1. Branch
As defined in the project's `.claude/rules/git.md`. If the project uses branches, the
main session hands over the command to create one.

## 2. Context — main session
Write `docs/spec/NNN-topic/context.md` from `templates/context.md`: the owner's request
in their words, goal, what was agreed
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

## 4. Approval
The owner replies **"approved"** (or the agreed word in their language). The main
session sets the status to `approved (YYYY-MM-DD)`. Without it, nothing moves forward.
A spec with any `[NEEDS CLARIFICATION: …]` marker cannot be approved: the main session
asks the owner and the planner updates the spec.

## 5. Plan — `planner`
`plan.md` from `templates/plan.md`: files, small steps, risks, **test list** (`testing` skill), new dependencies,
migrations (`data-migration` skill), UI text if any, design patterns if any, and manual
verification. If it does not fit in one reviewable change, split it into cycles.

`goldfish` review, fixed message: *"Read only `spec.md` and `plan.md` in
`docs/spec/NNN-topic/` and review the plan according to your instructions."* Approval as
with the spec.

## 6. Build — `developer`
One step at a time. For each test on the list: red, green, refactor. The developer does
one step, marks it in `plan.md` and returns. The main session reports it to the owner
and launches the next step, unless there was a deviation or the owner asked to approve
each step. If something unplanned shows up: stop and report. Verification runs after
the last step.

## 7. Verification
Commands in `CLAUDE.md` §9 (whole project) and in `.claude/rules/` (per area): tests,
lint, types if the stack has them, architecture, coverage of the change, report-only
checks. Without CI, the main session runs them locally, in an environment that does not
point to production. It also runs the manual verification of the plan (UI criteria in a
browser, including a mobile width, if a browser tool is available). It writes the
results to `docs/spec/NNN-topic/verification.md`.

## 8. Review — `code-reviewer`
Fixed message: *"Review the changes on the current branch against the main branch, with
`docs/spec/NNN-topic/spec.md`, `plan.md` and `verification.md` where they exist."* For
urgent and small levels: *"Review the changes on the current branch against the main
branch. Verification results: <pasted by the main session>."*

On `CHANGES NEEDED`, the developer fixes, step 7 runs again and the review repeats. Two
rounds at most; after that the owner decides.

## 9. Close — `closer`
The main session gives it a summary of what was decided. If the closer proposes moving a
rule to `CLAUDE.md`, the main session applies it with the owner's approval. It updates the project status,
the BACKLOG and the roadmap if any, and proposes an ADR if a decision was made. Then the
main session uses the `delivery` skill.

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
- [ ] Verification green (or reported, if there is no CI).
- [ ] No `[NEEDS CLARIFICATION: …]` left in the spec.
- [ ] Review verdict `PASS`.
- [ ] Accessibility and UI text per the project's rules, if there is a UI.
- [ ] No secrets, real data or personal data in code or logs.
- [ ] Status, BACKLOG and ADRs up to date.
