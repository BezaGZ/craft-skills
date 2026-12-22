# Evals

Test cases for the skills, in the format of Anthropic's `skill-creator` skill
(github.com/anthropics/skills, `skill-creator/references/schemas.md`).

| File | What it checks |
|---|---|
| `<skill>/trigger.json` | All skills except `adopt-method`. Whether the skill is chosen: 5 messages that should load it and 5 near misses that should not |
| `<skill>/evals.json` | Whether the skill behaves as written: a prompt and the expectations a reviewer checks |

`adopt-method` has no `trigger.json`: it runs only when the owner types `/adopt-method`
(`disable-model-invocation: true`), so there is no automatic choice to test.

## How to run them
In Claude Code, signed in, from this repository:

1. **Choice between skills.** In a scratch project, put all the skills in
   `.claude/skills/`, and make sure `~/.claude/skills/` and the account's synced skills
   hold no skills with the same names (they would be loaded instead). For each message
   of the `trigger.json` files, run
   `claude -p "<message>" --output-format stream-json --verbose` and read the first
   `Skill` tool call in the output. Run each message three times. A message passes if
   at least two of the three runs pick the expected skill (or, for a near miss, do not
   pick it).
2. **One description at a time.** Ask Claude to use `skill-creator` to run the trigger
   evaluation and the description improver for `<skill>` with `evals/<skill>/trigger.json`.
3. **Behavior.** Ask Claude to use `skill-creator` to run `evals/<skill>/evals.json`
   against `<skill>/` and grade each expectation. The expectations check the first turn
   only, unless the prompt contains the conversation so far.

Record the date, the Claude Code version and the model with each result: they change
over time.

## Assumptions of the behavior cases
Unless a prompt says otherwise, the `evals.json` cases assume:
- All eight skills are installed, and a subagent tool is available.
- `cycle` cases run in a project already adopted (instructions, status and
  `.claude/agents/` exist) that commits to its main branch, once per cycle unless the
  prompt says otherwise, with no cycle branches and
  no open rows in `docs/questions.md` for the area. Its instructions say
  `Pace: standard`, unless the prompt says they say `Pace: fast`.
- `adopt-method` cases run in a folder that holds what the prompt describes, and nothing
  else; when the prompt calls a file approved, the approval is already given; the file
  may not exist yet.
- `brainstorm` cases run with no project folder, unless the prompt describes one.
A run in a different setup can stop earlier for a valid reason (a missing skill, a
missing agent, a branch to create): record it, do not count it as a failure.

## Accepted overlap
A new feature that touches authentication or permissions can fairly load `cycle` or
`security` first: `cycle` applies `security` at full level, and `security` points to
`cycle` for the work. A miss between these two on such messages is recorded, not fixed.

## Results
The two rows below are historical: both counted 10 `adopt-method` cases that are no longer
in the set.

| Date | Run | Result | Notes |
|---|---|---|---|
| 2026-12-05 | Proxy, not Claude Code: Claude Sonnet chose one skill per message from the descriptions alone. Competing skills listed: engineering:debug, engineering:testing-strategy, engineering:code-review, engineering:incident-response, design:user-research. One run | 78 / 80 | Earlier descriptions. Misses: "change password" went to `security` (accepted overlap); "clean copy" missed `delivery` (description fixed) |
| 2026-12-05 | Same proxy, descriptions and trigger files of that day, one run (included `adopt-method`, which cannot be picked automatically; its 10 cases are no longer counted) | 79 / 80 | Miss: "login with roles" went to `cycle` (accepted overlap) |

A proxy run is not a substitute for step 1.
