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

craft-skills is a set of eight Agent Skills that give Claude Code and the Claude apps a
working method for software projects. A skill is a folder of instructions that Claude
loads when a task calls for it. The skills are stack-agnostic and fit new or existing
projects.

> [!NOTE]
> **Early status.** The method has not yet been validated over several real cycles.

> [!TIP]
> The skills are written in English. Claude talks to you and writes the project files in
> the language you choose.

## Why

Left to itself, a coding agent can guess the scope of a request, review its own
work, and patch a symptom without finding the cause. These skills put a step before
each. For a change that adds behavior, Claude writes a spec (a short document with the
problem, the scope and the acceptance criteria) and waits for your approval before it
codes. Separate Claude agents (subagents) that never receive the conversation review
the spec, the plan (the steps and the test list) and the code. A bug gets a cause and
a failing test before its fix. Every rule cites a verifiable source; house rules and
unverified claims are labeled.

## Example: the first reply to a change request

`cycle` is the skill that runs one change, from the request to the close. For a
change that adds behavior, its first reply plays back what it understood, each line
marked `said` (your words) or `assumed` (its proposal, with the reason). It states the cycle level (how much process the change
gets; see [A cycle, step by step](#a-cycle-step-by-step)). Then it asks a question only
if it needs one.

<details>
<summary><b>A fictitious request and the first reply of <code>cycle</code></b></summary>

The project is an online shop that already uses the method and does not use branches.

> **You:** Customers keep ordering products we no longer have. Staff need to mark a
> product as out of stock.
>
> **Claude:**
>
> What I understood:
> - `said` Customers order products the shop no longer has.
> - `said` Staff need to mark a product as out of stock.
> - `assumed` Left out: stock counts and automatic marking. Reason: you describe a
>   manual mark only.
>
> What I found: products appear in the catalog and in the search results, so the change
> touches both.
>
> Where this stands: intermediate level, because it adds behavior outside the critical
> areas (such as money, permissions and personal data); a system already exists (the
> folder has code with history); it can be specified as it stands, except for one fact
> only you know.
>
> One question, to write that example: given a product marked out of stock, when a
> customer opens its page, then what?
> - **A (recommended):** the page stays in the catalog, labeled "Out of stock", and the
>   product cannot be ordered. Reason: existing links keep working.
> - **B:** the product disappears from the catalog and from search.
>
> Reply "yes" to take A, or "B".

After your answer, `cycle` writes the context for the planner, the agent that writes
the spec and the plan. At this level they are one document. A reviewer agent that does
not receive the conversation reviews it before you approve it.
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

## Requirements

- Claude Code v2.1.271 or later. For the git lock (a local guard that blocks git
  write commands): v2.1.295 or later and `python3`.

## First steps

1. **Install** the skills ([Installation](#installation)).
   *Only an idea so far?* Start with `brainstorm`; no folder is needed yet. It produces
   a brief: a short document with the why, what success looks like, how much time the
   idea is worth and the first cycles. The brief feeds the next step.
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
5. **Run the foundation cycle**, the first item of the BACKLOG (the prioritized list of
   pending work): skeleton, tests, lint and, if there is a database, a test database
   (or, in an existing project, a safety net of tests).
6. **Ask for work in your own words.** The project's instructions already tell Claude
   which skill to use; see [Which skill, when](#which-skill-when).

> [!IMPORTANT]
> The skills tell Claude never to write to git. Every commit, push or release is a
> command it hands you to run. The only exception, if you choose it: a cloud session
> pushes its own cycle branch for you to review and merge.

## How it fits together

<img src="assets/skills-map.svg" width="100%" alt="Which skill, and when. In order: brainstorm, optional, for an idea whose why or scope is still open; adopt-method, once per project, sets up the method; cycle, for every change, at one of five levels: trivial, small, intermediate, full or urgent; delivery, to finish, hands you the git commands. cycle calls testing, security and data-migration when the change needs them. When something fails, debugging finds the cause and a failing test, then the fix goes through cycle. Agents never write to git; one optional exception: a cloud session pushes its own cycle branch.">

### Which skill, when

| Situation | Skill | What you get |
|---|---|---|
| An idea whose why or scope is still open | 💡 `brainstorm` | An approved brief in `docs/ideas/` |
| A new project, or ordering an existing one | 🧭 `adopt-method` | Instructions, rules, agents and documents |
| A feature or change | 🔁 `cycle` | Five levels: trivial, small, intermediate, full or urgent; spec, plan, tests and independent review when the level needs them |
| Something fails and nobody knows why | 🐞 `debugging` | Cause, failing test, then the fix |
| Saving, releasing or delivering | 📦 `delivery` | The git commands, explained, for you to run |
| Auth, permissions, personal data, money | 🔐 `security` | Checklist from OWASP ASVS 5.0, the Application Security Verification Standard (used by `cycle`) |
| Deciding what to test, cleaning a suite | 🧪 `testing` | Test list; characterization tests, which record how existing code behaves today (used by `cycle`) |
| A schema or data change | 🗄️ `data-migration` | Tested backup; expand-migrate-contract: add the new, copy the data, remove the old (used by `cycle`) |

Claude usually picks them from their descriptions and the project's instructions; type
`/<skill>` to force one. In Claude Code, `adopt-method` always needs `/adopt-method`.

## How a skill talks to you

`brainstorm`, `adopt-method` and `cycle` follow the same protocol: they look at the project
first, say where your request stands, and ask only what the project cannot answer. The
full rules are in [`adopt-method/interaction.md`](adopt-method/interaction.md).

### When you call a skill

<img src="assets/how-it-starts.svg" width="100%" alt="When you call a skill, step by step. 1. It looks first, without asking: instructions, BACKLOG, open questions, briefs and code. 2. It works out where your request stands: clear, business unclear or existing system. 3. Its first message has four parts: what it understood, in your words or as assumptions with a reason; what it found in the project; where this stands, with the level, or for adopt-method what it detected and the mode it recommends; and one thing: a question, up to four closed ones, or the next step it takes. 4. You answer: yes takes every recommendation, or change only what differs; open questions in your own words. If cycle asked nothing and no assumption is costly, it goes on. 5. It stops asking and writes when nothing has to be invented, the limit is reached, or you say start.">

### Where your request stands

<img src="assets/request-stands.svg" width="100%" alt="Where your request stands. The skill looks at the project first and says it in one line you can correct. Clear: no system yet, and one concrete example can be written; it goes to cycle. Business unclear: the example would need invented business facts; it goes to brainstorm first. Existing system: code already in use; it follows the same two paths, with safety-net tests before changing code. If the method is not set up in the project yet, adopt-method comes first.">

### What each skill asks you

<img src="assets/what-it-asks.svg" width="100%" alt="What each skill asks you, only what the project cannot answer. brainstorm, no fixed limit: the problem and who has it, what success looks like, how much time it is worth, what is left out; a summary every five questions. adopt-method, 12 questions or short rounds: stack and languages, data sensitivity and git flow, and where each document goes; it proposes a docs structure if you have none. cycle at trivial, small and urgent level: no questions, it states the level and works. cycle at intermediate level, up to 3: the problem, one concrete example, what is left out. cycle at full level, up to 6: the same three, what must never happen, odd cases and terms. Closed questions can come together, up to four, each with a recommended answer; a block counts as one question. The pace does not change these limits.">

## A cycle, step by step

A cycle is one change, from the request to the close (status, BACKLOG and cycle log
updated). The main session is the Claude
session you talk to; it calls five agents. The planner is the *elephant*: it has the
project's context. The *goldfish* and the code reviewer read only the files they are
pointed to, never the conversation, so they find what was taken for granted. Whoever
writes does not review their own work.

The numbers are the steps of [`cycle/SKILL.md`](cycle/SKILL.md).

<img src="assets/cycle-flow.svg" width="100%" alt="A cycle, step by step, with who does each step. 1. Branch: if the project uses branches, you create it before any document. 2. Context: the main session plays back what it understood and asks what is missing. 3. Spec: the planner writes it; the goldfish reviews it without context. 4. Approval: you reply approved. 5. Plan with the test list: the planner writes it; the goldfish reviews it and you approve it; at intermediate level spec and plan are one document, reviewed and approved once. 6. Build: the developer works test by test, red, green, refactor. 7. Verification: the main session runs every check. 8. Code review: the code reviewer reads the diff, spec, plan and verification, without the conversation, two rounds at most. 9. Close: the closer updates status, BACKLOG and the cycle log and proposes an ADR. Then delivery: you run the git commands. Trivial, small and urgent levels skip steps 2 to 5; trivial also skips the code review and the close. Urgent fixes first and adds the regression test before closing. At fast pace, planning stays the same; at intermediate level the developer does every step in one run, and intermediate and small get one code-review round; a change in a critical area is never affected.">

The level decides which steps run. Trivial: a text or a typo. Small: a contained fix or
refactor. Intermediate: new behavior outside the critical areas. Full: the change
touches a critical area (by default money, authentication and permissions, migrations
on production data, personal data, secrets). Urgent: you declare that production cannot wait.

## Pace: standard or fast

The pace is one line in your project's instructions, `Pace: standard` or `Pace: fast`.
Fast means: plan as in standard, build faster. `adopt-method` asks for it and recommends
one from your answers.

<img src="assets/which-pace.svg" width="100%" alt="Which pace. First: does the change touch a critical area, such as money, permissions, personal data, a migration with production data or secrets? If yes, standard, always, even in a fast project. If not: does the project have users in production, or would a mistake be costly to correct? If yes, standard. If not, for example a prototype, an internal tool or a project with no users yet, fast. At fast pace, planning stays as in standard: questions, spec, plan, the goldfish review and your approval. Only building is faster: at intermediate level the developer does every step in one run, and at intermediate and small level the code review gets one round, after which you accept or dismiss each finding.">

| | Standard | Fast |
|---|---|---|
| Questions, spec, plan, goldfish review, your approval | Yes | The same |
| Build (intermediate level) | The developer runs once per step of the plan | The developer does all the steps in one run; it stops if anything departs from the plan |
| Code review rounds (intermediate, small) | Up to two | One; if it asks for changes, you decide on each finding |
| Full verification | After the last step | The same |

At fast pace a cycle uses fewer tokens and less time, because the developer runs once
and there is one code-review round. The cost: more defects can reach later steps, where
they are found by you or by your users instead of by a reviewer. Neither effect has been
measured yet; the cycle log records the pace of every cycle so you can compare after 5
to 10 cycles.

Planning is never shortened, because a mistake in the requirements usually costs much
more to fix after the system is built than a mistake in the code (Sommerville, 2015,
ch. 4); extending that to the plan and its review is a house rule. At fast pace you can
still ask to approve each step; the developer then runs one step at a time.

- **Use standard** by default, and for anything with users in production.
- **Use fast** where a mistake is cheap to correct: a prototype, an internal tool, a
  project with no users yet.

If the line is missing, the pace is standard. You can ask Claude to change the line at
any time; the change applies from the next cycle and leaves a cycle in progress as it
is. To change one cycle only, say "this cycle in fast" (or "in standard") in your
request, for the whole cycle, or during it, from the next step. Fast only takes effect
at intermediate and small level. A change in a critical area is never affected: it runs
at full level exactly as in standard. At either pace nothing is built until you reply
"approved", and agents never write to git (cloud sessions: way C in
[`USAGE.md`](USAGE.md)). Rules: [`cycle/SKILL.md`](cycle/SKILL.md), "Pace". Criticality
as a reason for more discipline comes from Boehm and Turner, *Balancing Agility and
Discipline* (2003); the two paces themselves are house rules.

## Ways to work

You can decide and build in one Claude Code session (way A); decide in a Claude app chat
and build in Claude Code (B) or in a cloud session (claude.ai/code or `claude --cloud`)
that commits only to the cycle branch (C); or do both in one chat (D). How each works, the cloud-session rules and
message templates you can copy (asking for a cycle, building an approved one, reporting
a bug, picking up where you left off): [`USAGE.md`](USAGE.md).

## What gets created

<img src="assets/what-gets-created.svg" width="100%" alt="What gets created in your project. At the start: AGENTS.md and CLAUDE.md, the rules any agent follows; docs/status.md, where work stopped and the next step; docs/BACKLOG.md, prioritized pending work, 40 lines at most for the status; docs/README.md, the index; docs/decisions, one ADR per decision, starting with 0001; .claude/rules, rules per area; .claude/agents, the five agents of the cycle; .claude/settings.json and .claude/hooks, local guards. When needed: docs/spec, one folder per cycle; docs/ideas, briefs from brainstorm; docs/questions.md, open questions; docs/design, data design, threat model and architecture.md; docs/debug, bug investigations; docs/cycle-log.md, one line per cycle; docs/reference and docs/archive, client documents and closed reviews. If your project already has a structure, adopt-method maps it instead.">

With cloud sessions the git lock lives in `.claude/settings.local.json`. Sizes, owners and
when each file is created: [`adopt-method/file-guide.md`](adopt-method/file-guide.md).

<details>
<summary><b>AGENTS.md and CLAUDE.md</b></summary>

`AGENTS.md` holds what any coding agent must follow: the rules that never break, what to
read first, the skill map and the verification commands. `CLAUDE.md` imports it with
`@AGENTS.md` and adds only what is specific to Claude. Kept short on purpose: the Claude
Code documentation recommends under 200 lines.
</details>

<details>
<summary><b>docs/</b>: the project's memory</summary>

Status and backlog say where work stands; decisions record why, one ADR (architecture
decision record) per decision; `spec/` holds each cycle; `ideas/` and `debug/` hold
briefs and bug investigations.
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

The five agents of the cycle: planner, goldfish, developer, code reviewer and closer.
What each one does: [A cycle, step by step](#a-cycle-step-by-step).
</details>

<details>
<summary><b>.claude/settings.json and hooks/</b>: local guards</summary>

The git lock blocks git write commands. Other guards block reading `.env` and forbidden
paths, and remove AI attribution from commits if you chose no AI traces.

> [!WARNING]
> They are local aids, not security boundaries: branch protection on the server is the
> real barrier.
</details>

## Principles

- **Ask before acting.** Nothing is created, edited or deleted without approval.
- **No stack bias.** Tools come from the current official documentation of your stack.
- **Elephant-Goldfish.** Based on Google's
  [Elephant-Goldfish Model](https://github.com/google/elephant-goldfish-model) ("not an
  officially supported Google product"); this repository is independent of it.
- **Offer standard rules, not impose them.** A few are built in; the rest are offered
  (`adopt-method/standard-rules.md`).

## Reference

### Later: project-owned copies

Once a project's rules are settled, you can copy the working skills (not `adopt-method`)
into the project's `.claude/skills/` and adapt them. Use different `name:` values (e.g.
`myproject-cycle`), update the `skills:` lists in `.claude/agents/*.md`, rewrite each
`description`, note the commit you copied from, and keep the MIT notices.

### Testing the skills

`evals/` holds test cases for every skill. How to run them and the results so far:
[`evals/README.md`](evals/README.md).

### Use with other agents

<details>
<summary><b>What carries over to other coding agents</b></summary>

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
</details>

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
