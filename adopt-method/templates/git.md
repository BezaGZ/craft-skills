# Git — workflow

[Fill in with the interview answers. Delete the options not chosen.]

## Who runs git
Agents only read git. The owner runs add, commit, merge, tag and push with the commands
the `delivery` skill hands over.

## Remote and main branch
- Remote: [origin | none yet]. Main branch: [main].

## Flow
Option A — directly on the main branch: small, frequent commits; suitable for one person.
Option B — short-lived branches (`cycle/NNN-topic`, `fix/topic`) merged through pull
requests with green CI; main branch protected on the server if the plan allows it.
Source for both: trunk-based development (trunkbaseddevelopment.com; DORA,
"Trunk-based development", dora.dev).

## Cloud sessions
[Only if the project uses cloud sessions (claude.ai/code or `claude --cloud`). Delete
otherwise.]

A session knows it is in the cloud when the environment variable `CLAUDE_CODE_REMOTE`
is `true` (Claude Code documentation, cloud environments). Exception to "Who runs git",
only there:

- **Before:** the owner creates the cycle branch `[claude/]cycle-NNN` from the main
  branch, commits the cycle's documents (`docs/spec/NNN-topic/`, the status file,
  `docs/questions.md`) and pushes it. The cloud session starts from that branch.
- **During:** the session works on that branch. With commit per green step, it commits
  locally after each step without waiting (in a cycle at fast pace, once per run of the
  developer; for the files of a step left unfinished, `cycle` skill, step 6); it pushes
  nothing yet.
- **At the end, after the close (step 9):** one push of that branch, including the
  closer's updates. If the review did not reach `PASS` after two rounds (at fast pace:
  after its single round, unless the owner accepted or dismissed every finding, which
  counts as `PASS`; asking for one more round does not), it still pushes, with the
  status line saying "Not passed" and why; the owner decides.
- **Never:** another branch, the main branch, tags, or pull requests. The owner reviews,
  opens the pull request if any and merges. A later fix goes on a new branch the owner
  names, such as `[claude/]cycle-NNN.1`.
- **Author:** [name and email], with `git commit --author`. The committer is the cloud
  session's identity; if the history must show no AI traces, merge with squash (the
  owner is then the committer) and keep the branch prefix out of the merge message.
- **Barriers:** the main branch is protected on the server; that is the real barrier.
  The local git lock goes in `.claude/settings.local.json`, which must stay out of git
  (listed in `.gitignore`) so it does not reach the cloud session. It is per machine:
  each clone installs the lock again.
- **First run:** test once that a cloud session can push the owner-created cycle branch
  before relying on this way of working.
- **Requirements:** the repository on GitHub with the Claude GitHub App able to push;
  the skills enabled in the Claude account or committed in `.claude/skills/`; setup
  (dependencies, test database) in a `SessionStart` hook of `.claude/settings.json`
  that runs only when `CLAUDE_CODE_REMOTE` is `true` (it does not run in a Project's
  cloud threads).

## Deployment and rollback
[Existing project already deployed: filled during adoption. New project: asked at the
first deployment.]
- How a version is deployed: [steps or command, who runs it].
- How to go back to the previous version: [steps, how long it takes, who runs it].
- If a migration ran: backup and rollback per the migration plan (`data-migration`).

## Commits
- [Agreed format. E.g.: Conventional Commits 1.0.0, conventionalcommits.org.]
- [Message language.]
- [One commit per green step of the plan (recommended: small, easy to revert; DORA,
  "Working in small batches"; in a cycle at fast pace, one commit per run of the
  developer, covering the steps it completed: `cycle` skill, step 6) | one commit per
  cycle.]

## Authorship
- [Author.] [Whether AI traces are allowed in commits and pull requests.]

## Delivery (client projects)
- [If chosen: delivered copy without `docs/`, `.claude/` and instructions, built with
  `git archive` and `export-ignore` in `.gitattributes`.]
- [If chosen: delivered documentation matches the delivered tag and commit.]

## Integration and versions
- [Squash or merge, if branches are used.]
- [Agreed versioning scheme. E.g.: Semantic Versioning 2.0.0, semver.org, with annotated tags.]
