---
name: delivery
description: "Commits, pull requests, releases and deployments: reads git without changing it, explains, and hands over the commands. Use when saving, proposing or releasing work, or delivering a clean copy."
---

# Delivery

Sources: Semantic Versioning 2.0.0 (semver.org); Conventional Commits 1.0.0
(conventionalcommits.org); git documentation (git-scm.com/docs); the project's git rules
(`.claude/rules/git.md`).

## Main rule
This skill reads, explains and proposes. It never runs git writes, `git fetch`, or the
repository server's CLI or API. The owner runs each command and pastes the output.
Only exception: a cloud session (`CLAUDE_CODE_REMOTE` is `true`) in a project whose
`.claude/rules/git.md` has a "Cloud sessions" section; there, commit and push exactly as
that section says, and nothing else. The
remote, the main branch, the flow (direct or with branches and pull requests), the commit
format and the versioning scheme come from `.claude/rules/git.md`. Explanations go in the
owner's language.

## 1. Understand what is wanted
A single question if it is unclear: commit, pull request, release or deployment? A new
module is not a delivery: it is a full cycle (`cycle` skill).

## 2. Check the state (read only, one command per call)
| To know | Command |
|---|---|
| Current branch | `git branch --show-current` |
| Remotes | `git remote -v` |
| Changes and new files | `git status --porcelain` |
| Uncommitted detail | `git diff --stat`, `git diff` |
| Is the local main branch behind? | `git ls-remote origin <main>` vs `git rev-parse origin/<main>` |
| Branch commits | `git log --oneline origin/<main>..HEAD` |
| Changes against main | `git diff --stat origin/<main>...HEAD` |
| Published versions | `git for-each-ref --sort=-creatordate refs/tags` |
| What went in since the last one | `git log --oneline <tag>..origin/<main>` |

If the remote does not match the local state, ask the owner to run `git fetch` and
explain why. If there is no remote yet (`git remote -v` is empty), skip the rows that
use `origin`.

**Short form for a commit per green step** (`cycle` step 6): only `git status --short`,
then `git add <paths>` and `git commit -m "<step>"`; wait for "done". When the developer
does all the steps in one run (fast pace, unless the owner approves each step), this
form is handed over once per run, when the run ends or stops: one commit that covers the
completed steps, with a message that names them, without the files of a step left
unfinished. If one of those files was also changed by a completed step, point it out;
the owner decides whether to include the whole file or to wait. If the run stopped, wait
for "done" before the plan is changed or the developer is launched again. No push until
the code review says `PASS` (in a cycle at fast pace it counts the same when the owner
accepted or dismissed every finding of its single review round and the accepted fixes
are done; recorded in `review.md`, at small level in the cycle-log line; asking for one
more round does not count), except in the cloud-session case of `.claude/rules/git.md`.

## 3. Explain in plain words
Group the changes and point out the delicate ones: migrations, dependencies, possible
secrets (and whether `.gitignore` covers them), unwanted files, changes to agent
configuration, CI or design. If something does not match the spec, say so.

## 4. Propose
- **Commit:** `git add` with explicit paths (never `.` without checking); message in the
  project's format, explaining why that format. If the project commits per green step,
  one commit per step of the plan, named after the step (at fast pace, one per run of
  the developer: see the short form).
- **Pull request** (if the project uses branches): title in the project's format and the
  definition of done from the `cycle` skill. Without branch protection on the server, the
  owner checks CI by hand.
- **Release:** preconditions (clean tree, main branch equal to the remote); number per
  the project's scheme, explaining the rule (in SemVer, version 0.x allows any change: the
  increment rule is a project convention); notes from the commits; annotated tag and
  pushing the tag on its own.
- **Deployment:** follow `.claude/rules/git.md`, "Deployment and rollback"; if that
  section is empty, ask for it and propose filling it in before the first deployment.
  Before deploying, confirm how to roll back: previous version and, if there was a
  migration, the backup and the rollback from the migration plan (`data-migration`
  skill).
- **Clean copy for a client** (if `.claude/rules/git.md` has a "Delivery" section): the
  paths that must not be delivered (`docs/`, `.claude/`, the instructions and
  `.gitattributes` itself) are marked `export-ignore` in `.gitattributes`. The edit is
  proposed and made with the owner's approval, and it must be committed before the tag:
  `git archive` reads the attributes of the tree it archives. The owner then runs
  `git archive --format=zip -o <name>-<version>.zip <tag>` (git-scm.com/docs/gitattributes,
  git-scm.com/docs/git-archive). Before handing it over, list the contents of the ZIP and
  confirm no excluded path is inside.

## 5. Verify
The owner pastes the output; confirm with read-only commands or explain the error with
options. Fix nothing unless asked.
