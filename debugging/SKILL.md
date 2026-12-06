---
name: debugging
description: "Find the root cause before fixing: reproduce, compare, one hypothesis at a time, failing test, then the fix. Use for any bug, failing test, flaky test or unexpected behavior."
---

# Debugging

## Sources
- Agans, D. J. (2002). *Debugging: The 9 Indispensable Rules for Finding Even the Most
  Elusive Software and Hardware Problems*. AMACOM.
- Zeller, A. (2009). *Why Programs Fail: A Guide to Systematic Debugging*, 2nd ed.
  Morgan Kaufmann (scientific method: hypothesis, prediction, experiment, observation).
- Vincent, J. *systematic-debugging*, in *superpowers*, github.com/obra/superpowers (MIT;
  notice in `NOTICE-superpowers`). Adapted from it: the four phases, logging at
  boundaries, tracing a bad value backwards, waiting for conditions instead of fixed
  times, the stop signs and the warning signs. Its limit of three failed fixes is
  lowered here to two, to match the `cycle` skill.
- Git documentation, `git bisect`, git-scm.com/docs/git-bisect.
- Beyer, Jones, Petoff and Murphy (eds.) (2016). *Site Reliability Engineering*,
  O'Reilly: ch. 12 "Effective Troubleshooting" (stop the bleeding first, find the cause
  after) and ch. 15 "Postmortem Culture: Learning from Failure".

House rules, with no external source: the debug log and its location, and the handoff to
the `cycle` levels.

## Rules
1. **No fix without a cause.** Phases 1 to 3 come before any fix. Temporary logging and
   experiments are allowed; they are not fixes and are undone.
2. **Ask before acting**, as in the project's instructions. Reading is free; adding
   logging, changing configuration, installing something or creating the debug log is
   proposed first.
3. **Nothing against production.** Read production logs only if the owner provides them;
   reproduce in an environment that does not point to production, with fictitious data.
4. **No git writes.** `git log`, `git diff`, `git show` and `git blame` only read.
   `git bisect` changes the working tree: hand the commands to the owner (below).
5. **Write as you go** in the debug log, so the investigation survives a compacted
   conversation and leaves an audit trail (Agans, rule 6).

## Inside a cycle, as a subagent
When the `developer` subagent uses this skill, it does not talk to the owner: whatever
this skill says to propose or ask goes back to the main session as a proposal. At
intermediate and full level, a test that is not on the plan's list is proposed, not
written; at urgent and small level the reproducing test is part of the task. The main
session creates the debug log; the developer returns its observations and hypotheses
for the main session to record. The `cycle` limit of two failed attempts per step wins
over this skill's stop rules.

## 0. Frame the problem
One line each: symptom, expected behavior, actual behavior, since when, where
(environment, browser, user role), how often.

**If production is down or causing ongoing damage** (wrong money, corrupted data): the
owner decides first whether to stop it: deploy the previous version (procedure in
`.claude/rules/git.md`, "Deployment and rollback"; if it is empty, ask the owner how)
or disable the feature. The owner also
decides whether it is urgent (`cycle`, urgent level). That is
mitigation, not the fix; the investigation continues after it (SRE, ch. 12).

## 1. Reproduce and observe
- Read the whole error and stack trace: file, line, code, message.
- Reproduce it on demand with the fewest steps. If it cannot be reproduced, gather data
  instead of guessing (Agans, rule 3: "Quit thinking and look").
- What changed? Recent commits, dependencies, configuration, environment, data.
- If the bug appeared after a known deploy, read the diff between the two versions first
  (`git diff <good>..<bad>`); bisect only if the range is too large to read.
- To bisect, give the owner these commands to run, one at a time, pasting the output
  each time. At each step the owner runs the reproduction (or the failing test) and says
  whether the bug is there. First undo any temporary logging or experiment: the owner
  confirms that `git status --short` shows no modified tracked files (an untracked debug
  log does not get in the way).
  ```
  git bisect start
  git bisect bad                 # the current version has the bug
  git bisect good <commit>       # a version without it
  # test, then: git bisect good   or   git bisect bad   until git names the commit
  git bisect reset               # always, to return to the starting point
  ```
- Systems with several parts (browser → API → database, CI → build → deploy): propose
  temporary logging at each boundary, run once, and find which boundary breaks (divide
  and conquer: Agans, rule 4). Never log personal data or secrets.
- Error deep in the call stack: trace the bad value backwards to where it originates.

## 2. Compare
- Find similar code in the project that works. List every difference between the working
  case and the broken one.
- If the code follows a library or framework pattern, read its official documentation
  for the pinned version in full before assuming.

## 3. Hypothesis and experiment
- One hypothesis at a time, written down: "The cause is X, because Y. If true, then Z
  will happen when …" (Zeller: a hypothesis makes a prediction).
- The smallest experiment that confirms or rules it out. Change one thing at a time
  (Agans, rule 5). Undo the experiment if it did not confirm.
- Ruled out: a new hypothesis with what was learned. Never a second change on top of the
  first.
- If you do not understand something, say "I do not understand X" and look it up.

## 4. Fix
1. **Failing test first** that reproduces the bug (`testing` skill). Exception: at the
   `cycle` urgent level the regression test may come right after the fix, as that level
   says.
2. **One fix at the cause**, through the `cycle` level that fits ("Choose the level"): a
   critical area is never small, and only the owner declares urgent. No unrelated
   improvements in the same change.
3. Run the affected tests and the new one; then the project's verification commands.
4. Remove the temporary logging. Confirm with the original reproduction steps, not only
   with the test: "If you didn't fix it, it ain't fixed" (Agans, rule 9).
5. **Damage already done.** If the bug produced wrong data or wrong outputs (stored
   totals, issued reports, sent messages), list what was affected and since when, and
   propose the correction to the owner as a separate change (`data-migration` skill for
   data).
6. Optional, proposed to the owner: validation at other layers so the same bad value is
   stopped earlier next time.

## When to stop
- **Two failed fixes:** stop and report what was tried, what was learned and which
  assumption the attempts shared. What follows is the owner's decision.
- **Each fix uncovers a new problem somewhere else:** the design is probably the cause,
  not the line. Stop and propose options (keep patching, redesign the part); the owner
  decides. A redesign goes through `cycle` at intermediate or full level.
- **No root cause found** (environment, timing, an external service): document what was
  investigated, propose handling (retry, timeout, clear error message) and logging that
  would catch it next time.

## Flaky tests
A test that sometimes fails is a bug, in the test or in the code. Look for fixed waits
(`sleep`, timeouts) and replace them with waiting for the condition itself; look for
shared state between tests, order dependence, dates and time zones. Never re-run until
green and move on.

## Warning signs
If any of these is being thought, go back to phase 1:
- "Quick fix now, investigate later."
- "Let me just try changing X."
- "It's probably X" without evidence.
- Several changes at once, then run the tests.
- Skipping the failing test "because I'll check by hand".
- Listing fixes before tracing the data.
- The owner asks "is that really happening?" or says "stop guessing".

## Debug log
`docs/debug/YYYY-MM-DD-topic.md`, created when debugging starts, after a one-line
approval from the owner. If a cycle follows, its `context.md` links the log.

```markdown
# Debug: <symptom in one line>
- Expected / actual / since when / where:
- Reproduction steps:
## Observations
- <date> <what was seen, with file:line or log line>
## Hypotheses
| # | Hypothesis | Prediction | Experiment | Result |
|---|---|---|---|---|
## Cause
<one paragraph, with the evidence>
- Introduced in: <commit or cycle, if known>
## Damage
<what was affected and since when; correction proposed>
## Fix
<test that reproduces it; the change; verification>
```
