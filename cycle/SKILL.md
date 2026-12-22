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
- Boehm, B. and Turner, R. (2003). *Balancing Agility and Discipline: A Guide for the
  Perplexed*, Addison-Wesley: criticality (what a defect can cost) is one of five
  factors, with size, dynamism, personnel and culture, that decide how much discipline
  a project needs. Hence a pace per project, and critical areas that no pace relaxes.

House rules of the method, with no external source: the five levels, the limit of two
review rounds and of two failed attempts per step, the word "approved", blocking the
plan while questions remain open, the intake of step 2 with its limits, the cycle
log, and the two paces with what `fast` changes (planning is never shortened).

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
At urgent level in a project not yet adopted, do not stop: launch the agents as in a
chat; the owner gives the verification commands; there is no status line and no closer,
and the follow-up goes into the debug log. Propose `/adopt-method` after the incident.

**Neither the agents nor the main session write to git.** The `delivery` skill hands over
the commands and the owner runs them. Only exception: cloud sessions, as the project's
`.claude/rules/git.md` says in "Cloud sessions" (`delivery` skill).

## 0. Choose the level
| Level | When | Documents | Document review | Code review |
|---|---|---|---|---|
| **Trivial** | Text, a typo, a configuration value that changes no behavior | None | None | None: the main session edits, runs the affected check, adds the cycle-log line and hands over one commit with both |
| **Small** | Visual tweak, obvious and contained bug, refactor that keeps behavior, minor dependency update | None | None | `code-reviewer` |
| **Intermediate** | New behavior outside the critical areas | Spec and plan in one document | Goldfish on the one document (up to two rounds) | `code-reviewer` |
| **Full** | Touches a critical area | `spec.md` and `plan.md` | One per document | `code-reviewer` |
| **Urgent** | The owner declares that production cannot wait (down, or causing ongoing damage) | The debug log | None before the fix | `code-reviewer` |

**Critical areas** are listed in the "Critical areas" section of the project's
instructions. Defaults: money calculations, authentication and the permission model,
migrations on tables with production data, exposure of personal data, secrets.
**A change that touches a critical area is never trivial or small**; only urgent
overrides full. Such a change is never affected by the pace ("Pace").

**Who chooses.** The main session states the level and its reason in one line; the owner
can change it. The same line names the effective pace ("Pace" below).
When in doubt between trivial and small, small; between small and intermediate,
intermediate. A major dependency update or one with a security fix is
intermediate at least.

At intermediate and full level, the same line says whether a system already exists (the
folder has code with history, or the owner names one in use) and whether the request can
be specified as it stands (one concrete example can be written without inventing a
business fact). This is detected, never asked; the owner can correct it.

**One message.** That line, the playback of step 2 and its question, if there is one,
go in a single message. The branch command of step 1, when there is one, is handed over
in that same message: it does not add a turn (step 1 says when to wait for it).

**Urgent wins for the fix**, even in a critical area. Before closing, the regression
test is required; the closer adds to the BACKLOG ("Now") whatever the area's normal level
still requires (spec, wider tests, data correction).

At intermediate level, steps 3 and 5 produce one document (spec sections first, plan
sections once no `[NEEDS CLARIFICATION: …]` remains; `Assumed:` lines do not block),
reviewed and approved once. Fixed
message at that level: *"Read only `docs/spec/NNN-topic/spec.md` and review the spec and
the plan sections according to your instructions."*

## Pace
How fast a cycle is built, apart from its level. Two values: `standard` (this file as
written) and `fast`: the cycle is planned as in standard and built faster. At fast pace
the developer does all the steps in one run (at intermediate level) and the code review
has one round, so a cycle uses fewer tokens and less time, but more defects can reach
later steps. Fast is for work where a mistake is cheap to correct. Not measured yet: the
cycle log compares the two (step 9).

**Where it is set.** The line `Pace: standard | fast` in the "Way of working" section of
the project's instructions. No such line means standard. Only the owner changes it: for
the project, by asking to edit that line, which applies from the next cycle on and
leaves a cycle in progress as it is; for one cycle, by saying so ("this cycle in fast",
"this cycle in standard"), which does not edit the instructions. Only that phrase
changes the current cycle: it applies from the next step on, and the main session
updates `context.md` and the status line. The main session may recommend a pace; it
never switches on its own.

**Effective pace.** The pace a cycle really runs at. Take the first of these that
exists: what the owner said for this cycle; the pace in the "Active cycle" line of the
status; the "Pace" section of the cycle's `context.md`; the project's `Pace:` line.
Then: it is `fast` only if that value is fast and the level is intermediate or small;
at trivial, full and urgent level it is always `standard`. The main session writes the
effective pace in the level line and, where they exist, in `context.md` and the status
line, and gives it to the closer for the cycle log; the planner copies it from
`context.md` to the spec header.

**What fast changes.** At fast pace, these two things and nothing else:

| | Standard | Fast |
|---|---|---|
| 1. Build (intermediate) | One developer run per step of the plan | One developer run for all the steps |
| 2. Code review rounds (intermediate, small) | Two at most | One; on `CHANGES NEEDED` the owner decides on each finding |

At small level only item 2 applies: it has no plan, and the developer already does the
task in one run.

1. **One run.** The main session launches the developer once, with this line added to
   the task: *"Fast pace: do every pending step of the plan in this run, in order."*
   The developer works each step as in step 6 (red, green, refactor; the affected
   tests; the "Done when:" line), marks it in the plan as soon as it is done and goes
   on to the next without returning. It stops and returns at once, with the completed
   steps marked, in these cases: a deviation from the plan, something unplanned, a test
   that still fails after two attempts on the same step, or a step that turns out to
   touch a critical area (then the cycle becomes full level at standard pace, as
   below).
   The main session then follows step 6 and "Changing an approved plan" as written, and
   a new developer does the remaining steps in one run. When the run ends, the main
   session reports every step to the owner, and step 7 runs as in standard. If the
   owner asked to approve each step, the steps run one at a time, as in standard.
2. **One round.** The code reviewer runs once.
   - `PASS`: there is nothing to decide; go on to step 9.
   - `CHANGES NEEDED`: the main session shows the owner the findings and waits. The
     owner decides on each finding, as in "Findings of any review": accept it (the
     developer fixes it and step 7 runs again, with no new review) or dismiss it, with
     the reason. Or the owner asks for one more round: the developer fixes, step 7 runs
     again and the reviewer runs a second time; after that the owner decides, as in
     step 8.

   The decision is recorded in `review.md`; at small level, which has no cycle folder,
   in the summary the main session gives the closer and in the cycle-log line (findings
   accepted and dismissed). Where this file requires the verdict `PASS` (the push in
   step 6, the definition of done), only this counts the same: every finding accepted
   or dismissed, the accepted fixes done and step 7 green. Asking for one more round
   does not count. In a cloud session the push follows `.claude/rules/git.md`, "Cloud
   sessions".

**What no pace changes.**
- **Planning.** The intake and its limit of questions (step 2), the spec, the plan, the
  goldfish review and the owner's approval with the word "approved" are the same at
  both paces. Reason: fixing a requirements problem after the system is built usually
  costs much more than fixing a coding error (Sommerville, 2015, ch. 4, requirements
  validation); applying that to the plan as well is a house rule.
- **A change in a critical area is never affected.** It runs at full level exactly as
  in standard: one developer run per step and two code-review rounds. The level line
  says so: "full level, standard pace (critical area: …)".
- **A fast cycle that turns out to touch a critical area** (found at any step, at
  intermediate or small level) becomes full level at standard pace from that point. The
  main session says so, writes or updates `context.md` and updates the status line; it
  completes the intake of full level (step 2, with up to 6 questions in all); the
  planner writes or updates `spec.md` and `plan.md`; the goldfish reviews each; and the
  owner approves again. Nothing more is built before that approval; then the build goes
  one step per run and the code review has two rounds.
- Trivial, full and urgent levels: nothing changes at any pace.
- Verification (step 7): the same at both paces, including after every fix.
- Neither the agents nor the main session write to git.
- The `security` skill applies whenever the change calls for it.

Limiting fast to changes outside the critical areas is a house rule.

**Not part of fast.** A lighter model for the reviewers would save more, but is not
recommended yet: nothing measures what those reviews would miss. The agents keep the
model the project chose.

## Where the cycle is
At each step of a small, intermediate, full or urgent cycle, the main session updates one
line in the status file: `Active cycle: NNN topic, level, pace, step N`, where pace is
the effective pace, always written: `standard pace` or `fast pace` ("Pace"). Small and
urgent use the date and a short topic instead of NNN. A new session reads it and
continues from there. The closer sets it back to `Active cycle: none`. Trivial changes do
not use it.

## Findings of any review
The main session routes each finding of the goldfish or the code reviewer: a defect goes
to the planner (documents) or the developer (code); a question goes to the owner; a
finding the owner decides not to apply is marked "dismissed" in `review.md`, with the
reason. Only the owner dismisses.

## Before the cycle
- **A bug, a failing test or unexpected behavior:** the `debugging` skill finds the
  cause first; the fix then goes through the level that fits it, and `context.md` (when
  the level has one) links the debug log.
- **A vague idea** (a new product or module whose why or scope is open): the `brainstorm`
  skill produces an approved brief; each of its first cycles starts here, and
  `context.md` links the brief. A brief with status `draft` is not agreed: finish it in
  `brainstorm` first, or treat what it says as `assumed`.

## 1. Branch
As defined in the project's `.claude/rules/git.md`. If the project uses branches, the
main session hands over the command to create one. In a cloud session the owner created
it before (`git.md`, "Cloud sessions").

Wait for the owner's "done" only if the project uses branches and the cycle's branch
does not exist yet: then no document is written until it does, so nothing of the cycle
lands on the main branch. The playback and its question do not wait for it. If the
project does not use branches, or the branch already exists, there is nothing to wait
for (house rule).

**Built in another session** (decided in a chat, built in Claude Code or the cloud): the
build session checks that the base commit in `context.md` is an ancestor of `HEAD`
(`git merge-base --is-ancestor`); if not, or if there is no base commit, it records
`HEAD` as the base. It updates
the "Active cycle" line from there.

## 2. Context — main session
**Intake.** Trivial, small and urgent skip it.
1. **Look**: the request, the rows of `docs/questions.md` for this area, the linked
   brief or debug log, and the code the request names.
2. **Play back** in at most 5 lines: the problem and who has it; one concrete example of
   success, as a draft criterion in the project's format; what is left out. Mark each
   line `said` (the owner's words) or `assumed` (your proposal, with its reason). Do not
   describe the method. The limit is for this first playback: what the owner adds later,
   and the full-level items of 3, go to `context.md`, not into it.
3. **Ask** only for a line you could not write without inventing a business fact: at most
   3 questions at intermediate level, 6 at full. At full level also cover, if the request
   does not say: what must never happen, odd cases the owner already knows, and terms to
   define. Open questions go one per message; closed questions that do not depend on each
   other may go together, up to four in one message, each with the recommended option
   first (a block counts as one question).
4. **Stop** when those lines are written (at full level they include what must never
   happen, and the odd cases and terms when the change has any), the owner says to go on,
   or the limit is reached. What is still open goes to the planner as an open question.
   Wait for the owner only if you asked something or an `assumed` line would be costly to
   get wrong (data, money, permissions, a public contract); otherwise show the playback
   and go on. After two answers in a row of "I don't know" or "you decide", stop asking:
   propose defaults and note in `docs/questions.md` who can answer.

If the playback cannot be written at all (no example without inventing the business),
say so and propose `brainstorm`; if that skill is not available, ask one open question
about the why instead. Full tables, if available: `interaction.md` in the
`adopt-method` skill; this file is enough without it. (Illustrating requirements with
concrete examples: Adzic, *Specification by Example*, 2011; the limits are house rules.)

The limit covers every question of this step. When there are more than fit, in this
order: first the questions the applicable skills ask first about security and the
critical areas (for example `security/users-and-passwords.md`); then the open questions
of `docs/questions.md` that touch this area; then the rest of the intake. What does not
fit goes to the planner as an open question (house rule).

Asking for the change authorizes creating the documents of `docs/spec/NNN-topic/`, and
only those (project instructions, "Limits"); any other file still needs approval.

Then the main session writes `docs/spec/NNN-topic/context.md` from
`templates/context.md`: the base commit (output of `git rev-parse HEAD` before any
change), the effective pace, the owner's request in their words, the goal, the example,
at full level what must never happen, the odd cases and the terms to define, what was
agreed with the owner, what is only assumed, the open questions (what passed the limit or
stayed unanswered), constraints, what was ruled out, and which skills apply. Without it
the planner does not start. When calling the planner, the main session gives it the
absolute paths of `templates/spec.md` and `templates/plan.md`, of each skill listed in
`context.md`, and of `adopt-method/architecture.md`. The planner reads the documents
linked in the context (brief, debug log).

## 3. Specification — `planner`
`spec.md` from `templates/spec.md`: problem, scope, out of scope, criteria in the
project's format (Given / When / Then or EARS), risks.

In existing code: if the task touches code without reliable tests, the plan starts with
**characterization tests** (`testing` skill; Feathers, 2004, ch. 13).

Before the goldfish: if the spec has `[NEEDS CLARIFICATION: …]` markers, the main session
asks the owner and the planner updates the spec, so no review round is spent on known
gaps. If the spec already shows the work will not fit in about 10 plan steps, the planner
proposes splitting it now.

`goldfish` review, fixed message: *"Read only `docs/spec/NNN-topic/spec.md` and review
it according to your instructions."* Findings go to `review.md`. Two rounds at most;
after that the owner decides. Findings: see "Findings of any review".

## Questions, clarifications and pending decisions
- `[NEEDS CLARIFICATION: …]`: in `spec.md`, a doubt that changes what a criterion says
  (including a value that is part of the criterion). Blocks approval of the spec.
- "Pending decision": in `plan.md`, a value or rule a step needs that does not change any
  criterion (a page size, a label, a default). Blocks only the steps that depend on it.
- `docs/questions.md`: the main session records the questions that stay open beyond the
  current session, with their date. When answered, the answer goes into the spec, the
  plan, an ADR or `.claude/rules/<area>.md`, and the row is deleted.
A pending decision answered after the plan was approved: the planner fills in the value,
the owner confirms that single change in one line, and the plan stays approved. If the
answer changes a criterion, follow "Changing an approved spec".

## 4. Approval
The main session asks for approval naming the word: *"Reply 'approved' to continue"* (or
its equivalent in the owner's language). The owner replies with it. The main
session sets the status to `approved (YYYY-MM-DD)`. Without it, nothing moves forward.
A spec with any `[NEEDS CLARIFICATION: …]` marker cannot be approved: the main session
asks the owner and the planner updates the spec. `Assumed:` lines do not block: the
approval covers them, and the request for approval names them.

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
At fast pace the developer does all the steps in one run ("Pace", item 1), unless the
owner asked to approve each step.

- **Commit per green step**, if the project chose it (`.claude/rules/git.md`): after each
  green step the main session hands over the short form of `delivery` (`git status
  --short`, then `git add` and `git commit`) and waits for "done" before the next step.
  In a cloud session, it commits locally itself (`git.md`, "Cloud sessions"). When the
  developer does the steps in one run (fast pace), there is no stop between steps, so
  there is one commit per run: when the run ends or stops, the main session hands over
  that short form once, as one commit that covers the completed steps, with a message
  that names them; files of a step left unfinished stay out. If one of those files was
  also changed by a completed step, the main session points it out and the owner decides:
  include the whole file, or wait. It waits for "done" before step 7 or, if the run
  stopped, before the plan is changed or a developer is launched again (in a cloud
  session, one local commit per run). If the owner asked to approve each step, the commit
  is per step again. The owner still runs every commit. Nothing is pushed until the code
  review says `PASS` (at fast pace, or every finding accepted or dismissed by the owner:
  "Pace", item 2), except in the cloud-session case of `git.md`. Small commits are easy
  to review and revert (DORA, small batches).
- **Documents of `docs/design/`** that the plan's "Design" section names are updated by
  the developer, as steps of the plan.
- **Two failed attempts** on the same step: stop. The planner rewrites or splits the
  step, as in "Changing an approved plan" (if it changes the files or the tests, the
  plan returns to `draft` and is reviewed again). Then a new
  `developer` subagent does it with clean context, not the one that failed.

Verification of the whole project runs after the last step.

## Changing an approved plan
Something unplanned (a missing test, an extra file, a step in the wrong order): the
developer stops and reports; the planner updates `plan.md`; the owner confirms the
change in one line. If it changes the tests or the files of the plan, the plan returns
to `draft`, the goldfish reviews it again (a new round count starts) and the owner
approves it. A change to a criterion follows "Changing an approved
spec".

## 7. Verification
Commands in the "Verification" section of `CLAUDE.md` (or `AGENTS.md`) for the whole
project and in `.claude/rules/` (per area): full test suite, lint, types if the stack
has them, architecture, coverage of the change, report-only checks. The main session
always runs them locally, in an environment that does not point to production; CI, if
there is one, runs again after the push. If something fails, the developer fixes it and
step 7 runs again; this does not count as a review round, but the limit of two failed
attempts applies (step 6). It also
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

Findings: see "Findings of any review". On `CHANGES NEEDED`, the developer fixes, step 7
runs again and the review repeats. Two rounds at most; after that the owner decides.
At fast pace, at small and intermediate level, there is one round ("Pace", item 2).

## 9. Close — `closer`
The main session gives the closer a summary of what was decided, the effective pace
and, at urgent and small levels (no cycle folder), the level, review rounds, findings
accepted and dismissed, and the debug log if there is one. At trivial level there is no
closer. The closer updates the project status, the BACKLOG and the roadmap if any, adds
one line to `docs/cycle-log.md`, and proposes an ADR if a decision was made. With the
owner's approval, the main session applies what the closer proposes: moving a rule to
`CLAUDE.md` and moving closed documents to `docs/archive/` (fixing the links to them).
Then the main session uses the `delivery` skill.

Every 5 to 10 cycles, the main session shows the owner the cycle log: levels used,
pace, review rounds, findings dismissed, defects found later. If the project has cycles
at both paces, it compares the defects found later in each, counting only intermediate
and small cycles (the only levels fast changes), and says what it sees; the owner
decides whether to change the `Pace:` line. The method is adjusted with data, not
impressions.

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
- [ ] Every acceptance criterion has its test and it passes (urgent: the regression test).
- [ ] The status line no longer shows this cycle as active.
- [ ] No "Pending decision" left in the plan.
- [ ] Verification green (or reported, if there is no CI).
- [ ] No `[NEEDS CLARIFICATION: …]` left in the spec.
- [ ] Review verdict `PASS` (at fast pace, or every finding of the single round accepted
      and fixed, or dismissed by the owner; recorded in `review.md`, at small level in
      the cycle-log line. Asking for one more round does not count).
- [ ] Accessibility and UI text per the project's rules, if there is a UI.
- [ ] No secrets, real data or personal data in code or logs.
- [ ] Status, BACKLOG and ADRs up to date.
