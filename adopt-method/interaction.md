# Starting and asking: the shared protocol

Used by `brainstorm`, `cycle` and `adopt-method`. Each skill repeats the part it needs in
its own `SKILL.md`; this file holds the full tables. The shape of the first message, the
limits and the stop rules are house rules. Sources for the rest: Sommerville, *Software
Engineering*, 10th ed. (2015), ch. 4 (elicitation: open and closed interviews,
scenarios); Adzic, *Specification by Example* (2011) (illustrating requirements with
concrete examples).

## Before the first message
Look, without asking and without changing anything: the project's instructions, the
status, the BACKLOG, `docs/questions.md`, the briefs, and whether the folder holds code.

## Where the request stands
Detected and stated in one line with its reason; the owner corrects it. Never asked as a
question.

| Does a system exist? | Can one concrete example be written without inventing a business fact? | It is | Path |
|---|---|---|---|
| No | Yes | Clear | Specify (`cycle`) |
| No | No | The business must be understood first | `brainstorm`, then specify |
| Yes | Either | An existing system | As above, with characterization tests before changing code (`testing` skill) |

In all three: if the method is not set up in the project (no instructions and no agents
of the method), `adopt-method` comes first.

A system exists when the folder has code with history, or the owner names one ("the
current system", "it is in production"). The example is one Given / When / Then (or the
project's format) plus one line of what is left out.

## The first message
Four parts, in this order, without describing the method:
1. **What I understood**: 2 to 5 lines, each marked as the owner's words or as your
   assumption with its reason. Exception: `brainstorm` may use up to about 200 words
   when the owner described the idea at length, because an idea carries more than a
   task.
2. **What I found** in the project, only if it changes something.
3. **Where this stands**: the line above, with the level (`cycle`) or the mode
   (`adopt-method`).
4. **One thing**: a question, a block of closed questions, or the next step you will
   take on a "yes". In `cycle`, when there is no question and no assumption that would
   be costly to get wrong, there is nothing to wait for: show the playback and go on in
   the same turn (unless step 1 waits for the branch).

`adopt-method` has no request to play back: its part 1 is what it detected in the
project (`SKILL.md`, "Start").

## Ask or recommend
| Situation | Do |
|---|---|
| The project or its files answer it | Do not ask; state it as detected |
| Only the owner knows, and it changes what gets built | Ask: open while the why is unknown; 2 to 4 options, recommended first, once it is known |
| A defensible default, cheap to get wrong | Decide, write it down as an assumption, go on |
| A defensible default, costly to get wrong (data, money, permissions, a public contract) | Recommend with the reason and wait for the answer |
| The answer changes nothing now | Do not ask; if it will matter later, `docs/questions.md` |
| A value or business rule nobody approved | Never invent it (`cycle`, "Questions, clarifications and pending decisions") |

## One at a time, with one exception
Open questions go one per message. Closed questions that do not depend on each other may
go together, up to four in one message, each with its options and the recommended one
first; the owner answers "yes" to take every recommendation, or changes only what
differs.

## Limits
| Skill and level | Before writing | What is left goes to |
|---|---|---|
| `cycle`: trivial, small, urgent | No questions, no playback | — |
| `cycle`: intermediate | Playback and up to 3 questions | Open questions for the planner |
| `cycle`: full | Playback and up to 6 questions | Open questions for the planner |
| `brainstorm` | No fixed limit; every five questions, play back and offer to go on or to write the brief with what there is | "Open questions" of the brief |
| `adopt-method`: complete | The 12 questions of `interview.md` | `docs/questions.md` |
| `adopt-method`: guided | The rounds of `interview.md` | `docs/questions.md` |

A block of closed questions counts as one question. In `cycle` the limit covers every
question of step 2, in the order that step gives.

These limits are the same at both paces of a project (`Pace: standard | fast` in its
instructions): the fast pace changes how a cycle is built and how many code-review
rounds it has, never what is asked or planned (`cycle`, "Pace"; house rule).

## When to stop asking
| Signal | Do |
|---|---|
| The minimum can be written without inventing (`cycle`: problem, one example, what is left out, and at full level what must never happen, plus the odd cases and terms when the change has any; `brainstorm`: problem, success, appetite, what is left out) | Stop and write |
| The limit is reached | The rest becomes open questions in the document |
| The owner says "start" or "enough" | Write, with the assumptions visible |
| Two answers in a row of "I don't know" or "you decide" | Stop; propose defaults; note in `docs/questions.md` who can answer |
| `cycle` cannot write the playback at all | Propose `brainstorm` |
| Inside `brainstorm` the task turns out to be clear | End it and continue with `cycle` |
