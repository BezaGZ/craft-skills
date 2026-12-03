---
name: delivery
description: Delivery assistant. Use when the owner wants to save changes, propose them to the main branch, publish a release or deploy ("I want to push what I did", "I want to cut a release"). Reads the git state without modifying it, explains the changes and hands over the commands for the owner to run.
---

# Delivery

Sources: Semantic Versioning 2.0.0 (semver.org); Conventional Commits 1.0.0
(conventionalcommits.org); git documentation (git-scm.com/docs); the project's git rules
(`.claude/rules/git.md`).

## Main rule
This skill reads, explains and proposes. It never runs git writes, `git fetch`, or the
repository server's CLI or API. The owner runs each command and pastes the output. The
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
explain why.

## 3. Explain in plain words
Group the changes and point out the delicate ones: migrations, dependencies, possible
secrets (and whether `.gitignore` covers them), unwanted files, changes to agent
configuration, CI or design. If something does not match the spec, say so.

## 4. Propose
- **Commit:** `git add` with explicit paths (never `.` without checking); message in the
  project's format, explaining why that format.
- **Pull request** (if the project uses branches): title in the project's format and the
  definition of done from the `cycle` skill. Without branch protection on the server, the
  owner checks CI by hand.
- **Release:** preconditions (clean tree, main branch equal to the remote); number per
  the project's scheme, explaining the rule (in SemVer, version 0.x allows any change: the
  increment rule is a project convention); notes from the commits; annotated tag and
  pushing the tag on its own.
- **Deployment:** before deploying, confirm how to roll back: previous version and, if
  there was a migration, the backup and the rollback from the migration plan
  (`data-migration` skill).

## 5. Verify
The owner pastes the output; confirm with read-only commands or explain the error with
options. Fix nothing unless asked.
