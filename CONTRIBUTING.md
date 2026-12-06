# Contributing

Issues and pull requests are welcome. The method has the same rules for its own changes.

## Rules for a change
- **Every rule has a verifiable source** (book with chapter, standard with requirement
  ID, official documentation with URL). A rule without one is labeled "house rule".
- **The skills ask before acting and never write to git** (the only exception is the
  optional cloud-session rule in `adopt-method/templates/git.md`). A change must not
  weaken that.
- **No stack bias.** Tools and versions are looked up in the stack's official
  documentation; the skills do not ship fixed tools.
- **Descriptions stay at 200 characters or fewer** (limit of the Claude apps).
- **Content adapted from another project** keeps its license notice in the skill folder,
  as `debugging/` and `brainstorm/` do with `NOTICE-superpowers`.
- Examples use fictitious data and generic projects.

## Before opening a pull request
1. Run `bash scripts/package.sh` and check that every ZIP builds.
2. If you changed a description or added a skill, add or update its cases in `evals/`
   and run them as `evals/README.md` explains; add the result to its table.
3. Add a line to `CHANGELOG.md` under "Unreleased".
4. Explain in the pull request what changed, why, and its source.

## Reporting a problem
Open an issue with what you asked, what the skill did, what you expected, and your
Claude Code version. For security problems, see `SECURITY.md`.
