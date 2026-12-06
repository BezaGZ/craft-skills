# craft-skills

Claude Code skills for working with a method: specify before building, review without
the conversation's context, test what matters, and back every rule with a verifiable
source. They are stack-agnostic by design, for new or existing projects.

**Status:** early. The method has not yet been validated over several real cycles.

The skills are written in English. Claude talks to you and writes the project files in
the language you choose during the interview.

## Skills

| Skill | Purpose |
|---|---|
| `adopt-method` | Interviews the project, diagnoses it without changing anything, proposes a staged plan and, with approval, creates or edits the method's files |
| `cycle` | Context, specification, plan, TDD, review with the Elephant-Goldfish model, and close |
| `testing` | What to test, characterization tests for existing code, and audits of bloated test suites |
| `security` | Checklist based on OWASP ASVS 5.0 and Top 10:2025; migrating users and passwords |
| `delivery` | Guided commits, pull requests, releases and deployments: reads git, explains, and hands over the commands |
| `data-migration` | Schema and data changes in three phases, with backup and validation (relational databases) |
| `debugging` | Root cause before the fix: reproduce, compare, one hypothesis at a time, failing test, then the fix |
| `brainstorm` | Turns a vague idea into an approved brief (why, success, appetite, approaches, first cycles) before any spec |

## Principles

The skills instruct Claude to:

- **Ask before acting.** Nothing is created, edited or deleted without approval.
- **Cite a source for every rule.** House rules and unverified claims are labeled as such.
- **Avoid stack bias.** Tools are researched in the current official documentation of
  each project's stack.
- **Use the Elephant-Goldfish model.** An agent with the project's context (the
  elephant) plans; reviewers that do not see the conversation (the goldfish) find what
  was taken for granted. Based on Google's
  [Elephant-Goldfish Model](https://github.com/google/elephant-goldfish-model) ("not an
  officially supported Google product"); this repository is independent and not
  affiliated with it.
- **Offer standard rules, not impose them.** A few rules are built in; the rest are
  offered in the interview (`adopt-method/standard-rules.md`), and you pick.
- **Never write to git.** They hand over the commands; a person runs them. This is an
  instruction, not a guarantee; the optional git lock adds a local check, and branch
  protection on the server is the real barrier.

## Installation

Download the repository (**Code → Download ZIP** on GitHub, or `git clone`).

### Claude Code

Copy the eight folders directly into `~/.claude/skills/` (not as a `craft-skills`
subfolder):

```
cp -R adopt-method cycle testing security delivery data-migration debugging brainstorm ~/.claude/skills/
```

Check with `/skills`. Then, inside your project, run `/adopt-method`. It copies the
agents from `cycle/agents/` into the project's `.claude/agents/`; `cycle` cannot run
until they are there.

### Claude apps (claude.ai, desktop)

Build one ZIP per skill and upload each one in **Customize → Skills → + → Create skill →
Upload a skill**:

```
bash scripts/package.sh
```

The ZIPs land in `dist/`. Then, in a chat with the project's folder
connected, type `/adopt-method` (it only runs when you call it). In a chat there is no `.claude/agents/`: the `cycle` skill launches the
agents as subagents with the instructions in `cycle/agents/`; if the chat cannot launch
subagents, it says so, because a review without context cannot be guaranteed. The git
lock, `.claude/rules/` and the read-only git checks only work in Claude Code.

Skills uploaded to your account also sync to Claude Code (v2.1.273 or later, signed in
with the same account). If you also keep a local copy with the same name, keep only
one, to avoid confusion.

To update an uploaded skill: delete it in Customize → Skills and upload the new ZIP.

### Teams

Skills copied to `~/.claude/skills/` stay on that machine. Skills uploaded to your
account also load in your cloud sessions; on Team and Enterprise plans they can be shared
with the organization from Customize → Skills. Otherwise, the project can keep its own
versions (see "Later: project-owned copies").

## Example flow

1. `/adopt-method` → asks first whether you already have a method elsewhere and builds on
   it; then an interview one question at a time, a read-only diagnosis and a plan. You
   approve each batch.
2. Ask for a task. `cycle` picks a level (urgent, small, intermediate, full); when in
   doubt, intermediate, unless a critical area is touched.
3. The main session writes the context; the planner writes the spec; the goldfish
   reviews it.
4. You reply "approved". The planner writes the plan; the goldfish reviews it; you
   approve it.
5. The developer builds with TDD, one step at a time; `delivery` can hand you a commit
   per green step. The code reviewer checks the changes.
6. The closer updates status, backlog and the cycle log; `delivery` hands you the git
   commands.

## Reference structure

What a project looks like after `/adopt-method` with its default answers and a first
full-level cycle:

```
project/
├── CLAUDE.md                 # short rules for agents (optional: @AGENTS.md)
├── docs/
│   ├── README.md             # index of documents
│   ├── status.md             # current state, not a history
│   ├── BACKLOG.md
│   ├── questions.md          # open questions for whoever decides
│   ├── cycle-log.md          # one line per cycle
│   ├── ideas/                # briefs from brainstorm (when used)
│   ├── debug/                # one log per investigated bug
│   ├── decisions/            # ADRs
│   ├── design/               # data, permissions, design system (when needed)
│   ├── reference/            # client source documents (when there is a client)
│   ├── archive/              # closed audits and reviews
│   └── spec/NNN-topic/       # context, spec, plan, verification, review
│                             #   (full level; lower levels write fewer)
└── .claude/
    ├── settings.json         # deny rules, attribution, optional git lock and Stop hook
    ├── hooks/                # git_guard.py, stop_check.py (optional)
    ├── rules/                # git, dependencies, ui, api, security, data, testing
    ├── agents/               # planner, goldfish, developer, code-reviewer, closer
    └── skills/               # optional: project skills (recurring traps, own versions)
```

In an existing project, `/adopt-method` keeps the paths and conventions it already has
for status, backlog and decisions. Cycle documents always live in `docs/spec/`. Sizes,
owners and when each file is created: `adopt-method/file-guide.md`.

## Later: project-owned copies

Once a project's stack and rules are settled, you can copy the working skills (not
`adopt-method`) into the project's `.claude/skills/` and adapt them. The general skills
ask; the project's own versions already know the answers, and they travel with the
repository.

- Use different folder and `name:` values (e.g. `myproject-cycle`): a personal skill
  overrides a project skill with the same name.
- Update the `skills:` lists in `.claude/agents/*.md` and the skill names cited in
  `CLAUDE.md` and inside the copied skills.
- Rewrite each `description`, or the general skill may still be picked.
- Note the commit or tag you copied from, and keep the MIT copyright notice.

Note that precedence differs for agents: a project agent overrides a user agent with the
same name.

## Testing the skills

`evals/` holds test cases for every skill: messages that should and should not load it,
and expected behavior. How to run them and the results so far: `evals/README.md`.

## Requirements

- Claude Code v2.1.271 or later.
- For the optional git lock: Claude Code v2.1.295 or later and `python3`.
- For the optional Stop hook: `python3`.

## Main sources

- Google, *Elephant-Goldfish Model* — github.com/google/elephant-goldfish-model
- Winters, Manshreck and Wright, *Software Engineering at Google* (2020)
- Feathers, *Working Effectively with Legacy Code* (2004)
- Fowler, *Strangler Fig*; *Patterns of Enterprise Application Architecture* (2002)
- OWASP ASVS 5.0 and Top 10:2025
- Sommerville, *Software Engineering*, 10th ed. (2015)
- Anthropic, *Best practices for Claude Code* — code.claude.com/docs
- DORA, *2025 State of AI-assisted Software Development* — dora.dev

Each skill lists its full sources.

## License

MIT. See `LICENSE`.
