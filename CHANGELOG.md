# Changelog

Format: [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Versions follow
[Semantic Versioning](https://semver.org/); while in 0.x, any release may change the
method.

## [Unreleased]

### Added
- Pace per project: a line `Pace: standard | fast` in the project's instructions
  (`adopt-method/templates/CLAUDE.md`, "Way of working"), asked in the interview with a
  recommendation (catalog 48; `interview.md`, "Pace") and changeable at any time or for
  one cycle. `cycle` gains a "Pace" section: at fast pace a cycle is planned as in
  standard (same questions, spec, plan, goldfish review and approval) and built faster:
  at intermediate level the developer does all the steps in one run, stopping on any
  deviation, and the code review at intermediate and small level has one round. With
  commit per green step, a fast run hands over one commit for the steps it completed. A
  change in a critical area is never affected: it runs at full level as in standard.
  The cycle log records the pace; `templates/context.md` and `templates/spec.md` name
  it. Projects adopted before this change must copy `cycle/agents/closer.md` and
  `cycle/agents/developer.md` again into `.claude/agents/`. Explained in README ("Pace:
  standard or fast") and `USAGE.md`; cases added in `evals/cycle` and
  `evals/adopt-method`. Sources: Boehm and Turner (2003) for criticality; Sommerville
  (2015), ch. 4, for not shortening the planning; the paces are house rules, not yet
  measured.
- `adopt-method/interaction.md`: the shared protocol for starting and asking, used by
  `brainstorm`, `cycle` and `adopt-method`: shape of the first message, where the request
  stands (does a system exist; can one concrete example be written), ask or recommend,
  limits per level and when to stop asking.
- `cycle`, step 2: an intake before `context.md` at intermediate and full level: a
  playback of at most 5 lines marked `said` or `assumed`, and up to 3 or 6 questions.
  `templates/context.md` gains "Example of success", "Must never happen", "Odd cases",
  "Terms to define", "Assumed" and "Open questions". `templates/spec.md` and the
  planner accept `Assumed:` lines, which the approval covers and which do not block;
  the goldfish does not report them.
- `cycle`, step 1: when to wait for the cycle branch before writing documents.
- `docs/design/architecture.md` named in `file-guide.md` and `templates/docs-README.md`
  as the description of the system, apart from `.claude/rules/architecture.md`.
- `evals/README.md`: "Assumptions of the behavior cases".
- `adopt-method`: a document-structure step (`interview.md`, "Document structure"):
  proposes the structure of `file-guide.md` with the reason and source of each folder
  when the project has none, and maps the existing one when it has. `file-guide.md`
  gains "Why this structure", with sources.
- `brainstorm`: a stop rule, and an optional draft brief kept during the conversation.
- `USAGE.md`: four ways to work (Claude Code; Claude app + Claude Code; Claude app +
  cloud sessions; Claude app only) and message templates.
- README: seven diagrams as images at full width (`assets/skills-map.svg`,
  `how-it-starts.svg`, `request-stands.svg`, `what-it-asks.svg`, `cycle-flow.svg`,
  `which-pace.svg`, `what-gets-created.svg`); a section "How a skill talks to you" in
  three parts and one "A cycle, step by step". `scripts/diagrams.py` rebuilds them;
  `.gitignore` ignores `__pycache__/`.

### Changed
- `adopt-method` starts with one message (what it detected, the recommended mode, and
  one block asking for the mode and for approval of `docs/adoption.md`) instead of a
  sequence of single questions; the first-time explanation is offered, not asked.
- Closed questions that do not depend on each other may go in one block of up to four,
  each with a recommended option; open questions still go one at a time.
- `brainstorm`: the first message has a fixed shape.
- `evals/`: cases updated and added for the above.
- README: the Mermaid diagram is replaced by `assets/skills-map.svg`, and the file tree and
  the "When needed" table of "What gets created" by `assets/what-gets-created.svg`.
- Optional cloud-session rule (`adopt-method/templates/git.md`): a cloud session pushes
  only its own cycle branch; the git lock moves to `.claude/settings.local.json`.
- README: reordered as what it is, why, example, installation, first steps, how it
  works, what gets created and reference. Adds a "Why" section and a collapsed example of
  the first reply of `cycle`; defines its terms on first use. "Which skill, when" moves
  under "How it fits together"; the "Ways to work" table becomes a paragraph that points
  to `USAGE.md`; "Principles" drops the two bullets repeated elsewhere; "Requirements"
  moves right after "Installation"; "Later: project-owned copies", "Testing the skills"
  and a collapsed "Use with other agents" move under "Reference".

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
