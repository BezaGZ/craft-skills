# Using craft-skills day to day

## Ways to work

Pick the one that fits how you already work. In all of them, the files in
`docs/spec/NNN-topic/` and `docs/status.md` carry the work from one place to the other.

| Way | Where you decide (context, spec, plan, approvals) | Where it is built (developer, verification, review, close) | Git |
|---|---|---|---|
| **A. Claude Code only** | Claude Code | The same Claude Code session | You run the commands `delivery` hands you |
| **B. Claude app + Claude Code** | A chat in the Claude app (or Cowork) with the project folder connected | Claude Code on your machine, one session per cycle | You run the commands |
| **C. Claude app + cloud sessions** | A chat in the Claude app | A cloud session (claude.ai/code or `claude --cloud`), one per cycle | The session pushes only its cycle branch; you review and merge |
| **D. Claude app only** | A chat in the Claude app | The same chat, through the connected folder | You run the commands |

- **A** is the simplest: the agents, the rules and the git lock all work.
- **B** keeps the long conversation (ideas, questions, approvals) apart from the build.
  When the chat can launch subagents, `cycle` runs the planner and the goldfish there;
  if it cannot, it says so.
- **C** builds while you do something else. See "Cloud sessions" below.
- **D** suits planning, trivial and small changes. Hooks and the git lock are Claude
  Code features; do not count on them in a chat (this also applies to the chat in B
  and C).

Trivial and small changes do not need two places: do them where you are.

`/adopt-method` copies the agents to `.claude/agents/` when you choose B or C, even if
you run it in a chat; for C they are committed.

## A cycle in two places (B and C)

1. **In the chat:** ask for the change (template below). The main session states the
   level, writes the context (with the base commit), and at intermediate or full level
   the planner writes the spec, the goldfish reviews it and you approve; then the same
   for the plan (one document and one approval at intermediate level).
2. **Hand over** (C only): create the cycle branch (`claude/cycle-NNN` by default, as
   `git.md` says) from the main branch, commit `docs/spec/NNN-topic/`, `docs/status.md`
   and `docs/questions.md` if it exists, and push it.
3. **In Claude Code or the cloud session:** use the build template below. The build
   session checks the base commit, the developer builds step by step, verification runs,
   the code reviewer reviews, and the closer updates status and BACKLOG.
4. **Back in the chat** for the next cycle: "Where did we leave off?" reads
   `docs/status.md` (in C, after you merge or pull the cycle branch).

## Pace: standard or fast

Your project's instructions (`AGENTS.md` or `CLAUDE.md`, "Way of working") hold one
line: `Pace: standard` or `Pace: fast`. `/adopt-method` asks for it; without the line,
the pace is standard.

- **Standard:** the developer does one step of the plan per run, and the code review has
  up to two rounds.
- **Fast:** plan as in standard, build faster. The questions, the spec, the plan, the
  goldfish review and your approval are the same. Then two things change: at
  intermediate level the developer does all the steps of the plan in one run (it marks
  each step, runs its tests, and stops if anything departs from the plan or a test
  still fails after two attempts); and the code review (intermediate and small level)
  has one round: if it asks for changes you decide on each finding (fix without a new
  review, or dismiss), or ask for one more round.

**The trade-off.** At fast pace a cycle uses fewer tokens and less time because the
developer runs once and there is one code-review round. More defects can reach later
steps. Use it where a mistake is cheap to correct (a prototype, an internal tool, no
users yet); stay on standard otherwise. No figures are given because none have been
measured: every 5 to 10 cycles `cycle` shows you the cycle log, which records the pace
of each cycle and the defects found later.

**Why planning is not shortened.** A mistake in the requirements usually costs much
more to fix after the system is built than a mistake in the code (Sommerville, 2015,
ch. 4); extending that to the plan and its review is a house rule.

**Approving each step.** At fast pace you can still ask to approve each step; the
developer then runs one step at a time, as in standard.

**What fast never changes.** A change in a critical area (by default money,
authentication and permissions, migrations on production data, personal data, secrets)
is never affected: it runs at full level exactly as in standard. Verification is the
same at both paces. You still approve with "approved". Agents still never write to git
(cloud sessions: way C). The `security` skill still applies. If the project commits per
green step, at fast pace you get the commit commands once per run of the developer: one
commit that covers the steps it completed, with a message that names them. If the run
stopped, you run that commit before the plan is changed.

**To change it:** ask Claude to edit the `Pace:` line (it shows you the change first);
the new line applies from the next cycle. Or set it for one cycle ("this cycle in fast"
or "in standard"): in your request, for the whole cycle, or during it, from the next
step:
```
This cycle in fast. [the request]
```

## Cloud sessions (way C)

Chosen in the interview (catalog 42) and written in `.claude/rules/git.md`, "Cloud
sessions", which has the full rule. In short:
- The session commits locally as it goes and, after the close, pushes **only** its cycle
  branch, including the closer's updates. Never the main branch, tags or pull requests.
  You review, open the pull request if you use them, and merge.
- If the review did not reach `PASS`, the branch is still pushed, with "Not passed" in
  the status, so you decide.
- Protect the main branch on GitHub: that is the real barrier. The local git lock moves
  to `.claude/settings.local.json`, listed in `.gitignore`, so it keeps working on your
  machine and does not block the cloud. Each clone installs it again.
- Test once that a cloud session can push the cycle branch you created before relying
  on this way of working.

**Requirements**
- The repository on GitHub, with the Claude GitHub App able to push. Without a GitHub
  remote, `claude --cloud` uploads a bundle of the local repository instead, and that
  session can only push back if a GitHub connection with push access exists.
- The skills enabled in your Claude account or committed in `.claude/skills/`: cloud
  sessions do not read `~/.claude/skills/`.
- Setup (dependencies, test database) in a `SessionStart` hook of
  `.claude/settings.json` that runs only when `CLAUDE_CODE_REMOTE` is `true`. It does
  not run in a Project's cloud threads.

## Templates for your messages

Write them in your own language. Brackets are placeholders.

### Ask for a cycle (in the chat, or in Claude Code for way A)
```
Cycle [NNN]: [what, for whom, in one line]. Follow AGENTS.md.
[Belongs to docs/spec/NNN-topic/ | New spec.] Tell me the level first. Then write the
criteria and give them to me for approval; then the plan, also for approval. No code
before that.

1. [Part one]:
   - [behavior]
   - [behavior]
2. [Part two]:
   - [behavior]

For both: [shared rules, e.g. same scope and layout as the other reports, no database
changes if possible].

Rules: plan and design first; no duplicated or unused code; fictitious data only; do not
read [forbidden path]. Tell me which documents outside the plan (manuals, guides) will
need changes; do not change them.
```

### Build an approved cycle in Claude Code (way B)
```
Implement cycle [NNN]: the approved spec and plan are in docs/spec/[NNN-topic]/.
Follow AGENTS.md. Stop after each step and report.
```
"Stop after each step and report" makes the build go one step at a time at any pace.
Remove that sentence to let a cycle at fast pace do all the steps in one run.

### Build an approved cycle in a cloud session (way C)
```
Implement cycle [NNN] on branch [claude/cycle-NNN]: the approved spec and plan are in
docs/spec/[NNN-topic]/. Follow AGENTS.md and the "Cloud sessions" rule in
.claude/rules/git.md. Do not stop between steps unless something unplanned comes up;
push the branch after the close.
```

### Something is wrong
```
[What happens], expected [what should happen], since [when], in [where].
Find the cause before changing anything.
```

### Pick up where you left off
```
Where did we leave off? Read docs/status.md and tell me the next step.
```
