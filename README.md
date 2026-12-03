# craft-skills

Claude Code skills for working with a method: specify before building, review without
context, test what matters, and back every rule with a verifiable source. They work with
any stack, for new or existing projects.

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
| `data-migration` | Schema and data changes in three phases, with backup and validation |

## Principles

- **Ask before acting.** Nothing is created, edited or deleted without approval.
- **Every rule has a source.** House rules and unverified claims are labeled as such.
- **No stack bias.** Tools are researched in the current official documentation of each
  project's stack.
- **Elephant and goldfish.** An agent with context plans; reviewers without context find
  what was taken for granted.
- **Agents never write to git.** They hand over the commands; a person runs them.

## Installation

Copy all six folders into `~/.claude/skills/`, together: `adopt-method` copies the
agents from `cycle/agents/`. Then, inside your project, type `/adopt-method`.

## Requirements

- Claude Code v2.1.271 or later.
- For the optional git lock: Claude Code v2.1.295 or later and `python3`.

## Main sources

- Google, *Elephant-Goldfish Model* — github.com/google/elephant-goldfish-model
- Winters, Manshreck and Wright, *Software Engineering at Google* (2020)
- Feathers, *Working Effectively with Legacy Code* (2004)
- Fowler, *Strangler Fig*; *Patterns of Enterprise Application Architecture* (2002)
- OWASP ASVS 5.0 and Top 10:2025
- Sommerville, *Software Engineering*, 10th ed. (2015)

Each skill lists its full sources.

## License

MIT. See `LICENSE`.
