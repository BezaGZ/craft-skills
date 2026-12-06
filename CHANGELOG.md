# Changelog

Format: [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Versions follow
[Semantic Versioning](https://semver.org/); while in 0.x, any release may change the
method.

## [Unreleased]

### Added
- `USAGE.md`: four ways to work (Claude Code; Claude app + Claude Code; Claude app +
  cloud sessions; Claude app only) and message templates.

### Changed
- Optional cloud-session rule (`adopt-method/templates/git.md`): a cloud session pushes
  only its own cycle branch; the git lock moves to `.claude/settings.local.json`.

## [0.1.0] - 2026-12-05
First public release.

### Added
- `adopt-method`: first-steps question, check of installed skills, two modes (complete
  with defaults, guided interview), question catalog, file guide, tree of created files
  at the end. `AGENTS.md` and `CLAUDE.md` templates with the skill map already filled in.
- `cycle`: Elephant-Goldfish cycle with five levels (trivial, small, intermediate, full,
  urgent), critical areas, base commit for review, cycle log, active-cycle line in the
  status, pending decisions and risk table with fixed rows.
- A foundation cycle as the first BACKLOG item after adoption.
- `testing`, `security`, `delivery`, `data-migration`.
- `debugging`: root cause before the fix.
- `brainstorm`: from a vague idea to an approved brief.
- `evals/`: test cases for every skill.
- `CONTRIBUTING.md`, `SECURITY.md` and a banner (`assets/banner.svg`).
