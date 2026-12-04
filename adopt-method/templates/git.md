# Git — workflow

[Fill in with the interview answers. Delete the options not chosen.]

## Who runs git
Agents only read git. The owner runs add, commit, merge, tag and push with the commands
the `delivery` skill hands over.

## Flow
Option A — directly on the main branch: small, frequent commits; suitable for one person.
Option B — short-lived branches (`cycle/NNN-topic`, `fix/topic`) merged through pull
requests with green CI; main branch protected on the server if the plan allows it.
Source for both: trunk-based development (trunkbaseddevelopment.com; DORA,
"Trunk-based development", dora.dev).

## Commits
- [Agreed format. E.g.: Conventional Commits 1.0.0, conventionalcommits.org.]
- [Message language.]
- [One commit per green step of the plan (recommended: small, easy to revert; DORA,
  "Working in small batches") | one commit per cycle.]

## Authorship
- [Author.] [Whether AI traces are allowed in commits and pull requests.]

## Delivery (client projects)
- [If chosen: delivered copy without `docs/`, `.claude/` and instructions, built with
  `git archive` and `export-ignore` in `.gitattributes`.]
- [If chosen: delivered documentation matches the delivered tag and commit.]

## Integration and versions
- [Squash or merge, if branches are used.]
- [Agreed versioning scheme. E.g.: Semantic Versioning 2.0.0, semver.org, with annotated tags.]
