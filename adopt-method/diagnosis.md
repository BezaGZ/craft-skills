# Read-only diagnosis

Nothing is modified. Nothing runs against production: before running tests or scripts,
confirm which database and services the configuration points to (12-Factor, "Config",
12factor.net/config). Secret values are not read (OWASP Secrets Management Cheat Sheet);
only their existence and location are recorded. Commands that write (install, migrate,
format) only with approval and in a local or test environment.

| Area | What is measured | How / source |
|---|---|---|
| Business value | Which parts are critical to the business and which are barely used | Ask; cross with technical quality (Sommerville, ch. 9) |
| Hotspots | Files that change often and are complex | Change frequency from `git log` crossed with complexity (Tornhill, 2024) |
| Change coupling | Files that always change together | Temporal coupling from `git log` (Tornhill, 2024) |
| Knowledge | Parts only one person knows | Knowledge maps by author (Tornhill, 2024) |
| Static quality | Linter and type errors, complexity per function | Stack tools (`stack.md`); cyclomatic complexity (McCabe, 1976) |
| Tests | Do they pass? Duration, flaky tests, real coverage | Stack test runner, locally |
| Architecture | Dependencies between modules, cycles, available seams | Import graph; seams (Feathers, 2004, ch. 4) |
| Dependencies | Vulnerabilities, unsupported versions | Stack scanner, OSV database, end-of-life dates |
| Security | Secrets in code and history; ASVS checklist for the chosen level | Secret scanner; `security` skill |
| Data | Schema with or without migration history; tested backup | Migrations folder; ask |
| Recurring traps | Bugs that repeat on the same topic (dates, money, units, permissions) | `git log` messages of fixes; ask |
| Documentation | Useful README, written decisions, existing agent configuration. Document structure: none, partial or defined, and which role of `file-guide.md` each existing document covers | Reading; `interview.md`, "Document structure" |
| Delivery | CI, test environment, how it deploys and rolls back | CI files; ask |

## Report
- Baseline with numbers (to measure improvement later).
- The top 3 to 5 risks, ordered by impact.
- What is good and worth keeping.
- What could not be measured and why.

## Imported method (if Round 0 found one)
For each piece of the owner's existing method (instructions, templates, agents, scripts):
**take** as is, **adapt** to this project, or **does not apply**, with one line of reason.
- Client-specific content (names, codes, contract rules, data) is never copied; it is
  listed so the owner can confirm it stays out.
- Scripts that check files or paths are adapted to this project's paths and run once
  before being proposed.
- Documents that grew past their limit (`file-guide.md`) are split, not copied whole.
The table goes into `docs/adoption.md` (the one file approved at the start of the
interview).
