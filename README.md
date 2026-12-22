<p align="center">
  <img src="assets/banner.svg" alt="craft-skills: spec before code, review without context, cause before fix, a source for every rule">
</p>

<p align="center">
  <img alt="Claude Code" src="https://img.shields.io/badge/Claude_Code-skills-D97757?logo=claude&logoColor=white">
  <img alt="Agent Skills" src="https://img.shields.io/badge/format-Agent_Skills-6E56CF">
  <img alt="OWASP ASVS 5.0" src="https://img.shields.io/badge/OWASP-ASVS_5.0-000000?logo=owasp&logoColor=white">
  <img alt="Stack agnostic" src="https://img.shields.io/badge/stack-agnostic-0E7A52">
  <img alt="Status: early" src="https://img.shields.io/badge/status-early-C98A15">
  <img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-5A6570">
</p>

Skills for Claude Code and the Claude apps to work with a method: specify before
building, review without the conversation's context, find the cause before fixing, and
back every rule with a verifiable source. Stack-agnostic, for new or existing projects.

> [!NOTE]
> **Early status.** The method has not yet been validated over several real cycles.

> [!TIP]
> The skills are written in English. Claude talks to you and writes the project files in
> the language you choose.

## First steps

1. **Install** the skills ([Installation](#installation)).
   *Only an idea so far?* Start with `brainstorm`; no folder is needed yet. Its brief
   feeds the next step.
2. **Open your project** (an empty folder with `git init` and a first commit is enough)
   and type `/adopt-method`. Its first message says what it found and recommends a
   mode; reply "explain" if it is your first time and it shows these steps first.
3. **Choose a mode:**
   - **Complete with defaults:** about a dozen questions; everything else uses the
     standard rules already set. Recommended for new projects.
   - **Guided interview:** you decide each rule. Recommended for existing projects.
4. **Approve the plan.** Before that, only the interview notes (`docs/adoption.md`) are
   created, with your approval. At the end it shows the files it created and what each
   one is for.
5. **Run the foundation cycle**, the first item of the BACKLOG: skeleton, tests, lint
   and a test database (or, in an existing project, a safety net of tests).
6. **Ask for work in your own words.** The project's instructions already tell Claude
   which skill to use; see [Which skill, when](#which-skill-when).

> [!IMPORTANT]
> The skills tell Claude never to write to git. Every commit, push or release is a
> command it hands you to run. The only exception, if you choose it: a cloud session
> pushes its own cycle branch for you to review and merge.

## How it fits together

<p align="center">
  <img src="assets/skills-map.svg" width="420" alt="Which skill, and when. brainstorm, optional: an idea whose why or scope is still open; you get an approved brief. adopt-method, once: sets up the method in a new or existing project. cycle, every change, at one of five levels: trivial, small, intermediate, full or urgent; it calls testing, security and data-migration when the change needs them. delivery, to finish: explains the changes and hands you the git commands. When something fails, debugging finds the cause and a failing test, then the fix goes through cycle. Agents never write to git; one optional exception: a cloud session pushes its own cycle branch.">
</p>

## How a skill talks to you

`brainstorm`, `adopt-method` and `cycle` follow the same protocol: they look at the project
first, say where your request stands, and ask only what the project cannot answer.

<p align="center">
  <img src="assets/how-it-starts.svg" width="420" alt="When you call a skill: brainstorm, adopt-method and cycle follow the same protocol. 1. It looks first, without asking: instructions, BACKLOG, open questions, briefs and code. 2. It says where your request stands, in one line you can correct; if the method is not set up yet, adopt-method comes first. Clear, when there is no system yet and one concrete example can be written, goes to cycle; business unclear, when the example would need invented facts, goes to brainstorm; an existing system goes to cycle as above, with safety-net tests before changing code. 3. Its first message has four parts: what it understood, what it found, where this stands (adopt-method shows what it detected and the mode it recommends), and one thing: a question, up to four closed ones, or the next step it takes. 4. You answer: yes takes every recommendation, or change only what differs; open questions in your own words. If cycle asked nothing and no assumption is costly, it goes on. 5. It stops asking and writes when nothing has to be invented, the limit is reached, or you say start.">
  &nbsp;
  <img src="assets/what-it-asks.svg" width="420" alt="What each skill asks you, only what the project cannot answer. brainstorm, no fixed limit: the problem and who has it, what success looks like, how much time it is worth, what is left out; a summary every five questions. adopt-method, 12 questions or short rounds: stack, languages, data sensitivity, git flow, and where each document goes; it proposes a docs structure if you have none. cycle at trivial, small and urgent level: no questions, it states the level and works. cycle at intermediate level, up to 3: the problem, one concrete example, what is left out. cycle at full level, up to 6: the same three, what must never happen, odd cases and terms. Closed questions can come together, up to four, each with a recommended answer; a block counts as one question.">
</p>

The full rules are in [`adopt-method/interaction.md`](adopt-method/interaction.md).

## Which skill, when

| Situation | Skill | What you get |
|---|---|---|
| An idea whose why or scope is still open | 💡 `brainstorm` | An approved brief in `docs/ideas/` |
| A new project, or ordering an existing one | 🧭 `adopt-method` | Instructions, rules, agents and documents |
| A feature or change | 🔁 `cycle` | Five levels, from trivial to full; spec, plan, tests and independent review when the level needs them |
| Something fails and nobody knows why | 🐞 `debugging` | Cause, failing test, then the fix |
| Saving, releasing or delivering | 📦 `delivery` | The git commands, explained, for you to run |
| Auth, permissions, personal data, money | 🔐 `security` | ASVS 5.0 checklist (used by `cycle`) |
| Deciding what to test, cleaning a suite | 🧪 `testing` | Test list, characterization tests (used by `cycle`) |
| A schema or data change | 🗄️ `data-migration` | Backup, expand-migrate-contract (used by `cycle`) |

Claude usually picks them from their descriptions and the project's instructions; type
`/<skill>` to force one. In Claude Code, `adopt-method` always needs `/adopt-method`.

## Ways to work

| Way | Decide in | Build in |
|---|---|---|
| A | Claude Code | The same session |
| B | A Claude app chat (or Cowork) | Claude Code, one session per cycle |
| C | A Claude app chat | A cloud session, one per cycle; it commits only to the cycle branch |
| D | A Claude app chat | The same chat |

How each works, the cloud-session rules and message templates you can copy (asking for
a cycle, building an approved one, reporting a bug, picking up where you left off):
[`USAGE.md`](USAGE.md).

## What gets created

Only the essentials at the start; the rest appears the first time it is needed.

**At the start**

```
project/
├── AGENTS.md            rules that never break, skill map, verification commands
├── CLAUDE.md            @AGENTS.md plus Claude-specific lines
├── docs/
│   ├── README.md        index of documents
│   ├── status.md        where work stopped and the next step (40 lines max)
│   ├── BACKLOG.md       prioritized pending work
│   └── decisions/       ADRs, starting with 0001 (method and stack)
└── .claude/
    ├── settings.json    forbidden paths, git lock, AI attribution (as you chose;
    │                    with cloud sessions the lock is in settings.local.json)
    ├── hooks/           git_guard.py
    ├── rules/           git, dependencies, testing, security (+ ui, api, data by stack)
    └── agents/          planner, goldfish, developer, code-reviewer, closer
```

**When needed**

| File or folder | Appears when |
|---|---|
| `docs/spec/NNN-topic/` | The first cycle starts |
| `docs/cycle-log.md` | The first cycle closes |
| `docs/questions.md` | The first open question comes up (in the complete mode, often during adoption) |
| `docs/ideas/` | `brainstorm` writes a brief |
| `docs/debug/` | `debugging` investigates a bug |
| `docs/design/`, `docs/reference/`, `docs/archive/` | There is a design, a client document or a closed review to keep |

<details>
<summary><b>AGENTS.md and CLAUDE.md</b></summary>

`AGENTS.md` holds what any coding agent must follow: the rules that never break, what to
read first, the skill map and the verification commands. `CLAUDE.md` imports it with
`@AGENTS.md` and adds only what is specific to Claude. Kept short on purpose: the Claude
Code documentation recommends under 200 lines.
</details>

<details>
<summary><b>docs/</b>: the project's memory</summary>

Status and backlog say where work stands; decisions record why; `spec/` holds each cycle;
`ideas/` and `debug/` hold briefs and bug investigations. Sizes, owners and when each
file is created: `adopt-method/file-guide.md`.
</details>

<details>
<summary><b>.claude/rules/</b>: rules per area</summary>

One file per area. Those with `paths:` load only when that area is touched; git and
dependencies always apply. Written from the official
documentation of your stack's pinned versions. `data.md` only appears if the project
has a database.
</details>

<details>
<summary><b>.claude/agents/</b>: the Elephant-Goldfish model</summary>

The planner (elephant) has the project's context. The goldfish and the code reviewer do
not receive the conversation, so they find what was taken for granted.
Whoever writes does not review their own work.
</details>

<details>
<summary><b>.claude/settings.json and hooks/</b>: local guards</summary>

Blocks git write commands and reading `.env` and forbidden paths; removes AI attribution
from commits if you chose no AI traces.

> [!WARNING]
> They are local aids, not security boundaries: branch protection on the server is the
> real barrier.
</details>

## Installation

Download the repository (**Code → Download ZIP** on GitHub, or `git clone`).

<details>
<summary><b>Claude Code</b></summary>

Copy the eight folders directly into `~/.claude/skills/` (not as a `craft-skills`
subfolder):

```
cp -R adopt-method cycle testing security delivery data-migration debugging brainstorm ~/.claude/skills/
```

Check with `/skills`. Then, inside your project, run `/adopt-method`.
</details>

<details>
<summary><b>Claude apps (claude.ai, desktop)</b></summary>

Build one ZIP per skill and upload each one in **Customize → Skills → + → Create skill →
Upload a skill**:

```
bash scripts/package.sh
```

The ZIPs land in `dist/`. In a chat with the project's folder connected, ask for it by
name: "use the adopt-method skill". The packaged copy leaves out
`disable-model-invocation`, a Claude Code field the apps do not accept; the skill's
text still says to run it only when you ask. In a chat, the `cycle` agents run as subagents when the chat can launch them; the git lock and
`.claude/rules/` only work in Claude Code. To update a skill: delete it and upload the
new ZIP. Skills uploaded to your account also sync to Claude Code when you sign in with the same
account (v2.1.273 or later; one-way, not with an API key).
</details>

<details>
<summary><b>Teams</b></summary>

On Team and Enterprise plans, uploaded skills can be shared with specific people (groups
on Enterprise) or published to the whole organization from Customize → Skills;
publishing may require review. Otherwise, the project can keep its own copies
([Later: project-owned copies](#later-project-owned-copies)).
</details>

## Use with other agents

The seven working skills follow the open Agent Skills format (agentskills.io), which
other coding agents also read; `adopt-method` uses a Claude Code field
(`disable-model-invocation`). They have not been tested in other agents. What should
carry over and what will not:

| Should carry over | Claude Code only |
|---|---|
| The skills' rules, steps and templates | The agents in `.claude/agents/` |
| `AGENTS.md` | Hooks and `.claude/settings.json` |
| The `docs/` structure | `CLAUDE.md` imports and `.claude/rules/` with `paths:` |

In another agent, the review without context still needs a separate session or
subagent; check what that tool offers.

## Principles

- **Ask before acting.** Nothing is created, edited or deleted without approval.
- **Cite a source for every rule.** House rules and unverified claims are labeled.
- **No stack bias.** Tools come from the current official documentation of your stack.
- **Elephant-Goldfish.** Based on Google's
  [Elephant-Goldfish Model](https://github.com/google/elephant-goldfish-model) ("not an
  officially supported Google product"); this repository is independent of it.
- **Offer standard rules, not impose them.** A few are built in; the rest are offered
  (`adopt-method/standard-rules.md`).
- **Never write to git.** The skills hand over the commands; you run them. The one
  exception, if you choose it, is a cloud session committing to its own cycle branch.

## Later: project-owned copies

Once a project's rules are settled, you can copy the working skills (not `adopt-method`)
into the project's `.claude/skills/` and adapt them. Use different `name:` values (e.g.
`myproject-cycle`), update the `skills:` lists in `.claude/agents/*.md`, rewrite each
`description`, note the commit you copied from, and keep the MIT notices.

## Testing the skills

`evals/` holds test cases for every skill. How to run them and the results so far:
[`evals/README.md`](evals/README.md).

## Requirements

- Claude Code v2.1.271 or later. For the git lock: v2.1.295 or later and `python3`.

## Main sources

- Google, *Elephant-Goldfish Model*
- Sommerville, *Software Engineering*, 10th ed. (2015)
- Winters, Manshreck and Wright, *Software Engineering at Google* (2020)
- Feathers, *Working Effectively with Legacy Code* (2004)
- Agans, *Debugging: The 9 Indispensable Rules* (2002)
- OWASP ASVS 5.0 and Top 10:2025

Each skill lists its full sources. `debugging` and `brainstorm` adapt parts of
[superpowers](https://github.com/obra/superpowers) (MIT); notices in each folder.

## License

MIT. See `LICENSE`.
