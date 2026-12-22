# Question catalog

The interview (`interview.md`) draws from this catalog. Detect first; ask only what the
repository or the owner's existing method does not already answer. Applies: **N** new
project only, **E** existing only, **A** both. Priority: **P1** always, **P2** only if the
area exists in the project.

## Round 0. Existing method (always first)
| # | Question | Applies | Decides | Written in |
|---|---|---|---|---|
| 1 | Do you already have a working method in another project (instructions, spec and plan templates, agents)? Where, and may I read it? | A, P1 | Use it as the base instead of the default structure | ADR 0001 "source method"; `docs/adoption.md` |
| 2 | From that method, what stays, what changes, and what grew too much? | A, P1 if question 1 is yes | Rules carried over and size limits | `docs/adoption.md` |
| 3 | Which names and paths do you already use (instructions, status, backlog, `spec/NNN`)? | A, P1 if question 1 is yes | Paths, no renaming for taste | `CLAUDE.md`, `docs/README.md` |
| 4 | What is specific to that client and must not be copied (names, codes, contract rules, data)? | A, P1 if question 1 is yes | Exclusion list when adapting | `docs/adoption.md` |

## Product and users
| # | Question | Applies | Decides | Written in | Source |
|---|---|---|---|---|---|
| 5 | Priorities, in order, when two options compete (e.g. security, consistency, visual quality, speed) | A, P1 | Tie-breaker for every decision | `CLAUDE.md`, "Priorities" | House rule |
| 6 | What it does, who uses it, with which roles, devices and connection. Users in production? (E) | A, P1 | Caution, widths to check, change windows | `CLAUDE.md` header | Sommerville, ch. 4 |
| 7 | Who decides business rules? Is there a source document (contract, requirements)? Where do open questions go? | A, P1 | Pending-decision flow and traceability | `docs/reference/`, `docs/questions.md` | Sommerville, ch. 4 |
| 8 | Expected volume in 1 to 3 years (rows, concurrent users) | A, P2 | Server-side lists, indexes, performance budget | `rules/api.md` | House rule |

## Standardization
| # | Question | Applies | Decides | Written in | Source |
|---|---|---|---|---|---|
| 9 | Official documentation of each part, with the major version pinned. Framework-native patterns first? | A, P1 | Sources of truth; divergence is debt | Header of each `rules/<area>.md` | House rule |
| 10 | Style guide, formatter, linter; max lines per file; comment policy | A, P1 | Code rules | `rules/<area>.md` | Stack style guides; *SWE at Google*, ch. 8 |
| 11 | One component library, or own components? May controls the library already offers be rebuilt? | A, P2 | One way to build UI | `rules/ui.md` | Nielsen, heuristic 4 (consistency) |
| 12 | Design system? Tokens, light or dark mode, widths to check, accessibility level | A, P2 | No literal values; list of widths | `docs/design/design-system.md`, `rules/ui.md` | WCAG 2.2 AA |
| 13 | Mandatory states (loading, empty, error). Where UI text lives; toast vs form error; what needs confirmation | A, P2 | Definition of a finished screen | `rules/ui.md` | Nielsen, heuristics 1, 5 and 9 |
| 14 | Language of code, tests, database, commits, docs and UI; locale and date format | A, P1 | Naming conventions | `CLAUDE.md`, "Language" | House rule |
| 15 | Folder structure and dependency rules between modules. Does a test check them? | A, P1 | Verifiable architecture | `rules/architecture.md` and the test | Ford, Parsons and Kua (2017) |
| 16 | Writing rules: no emojis, absolute dates, no references to specs or tools in code | A, P2 | Style of docs and commits | `CLAUDE.md`, "Way of working" | House rule |

## Security: decisions
| # | Question | Applies | Decides | Written in | Source |
|---|---|---|---|---|---|
| 17 | Data sensitivity and legal duties. What is the worst that can happen, and who would try it? Which areas are critical? | A, P1 | ASVS level, a short threat model, the critical areas | ADR; `docs/design/threats.md`; `CLAUDE.md`, "Critical areas" | OWASP ASVS 5.0; Threat Modeling Cheat Sheet |
| 18 | Own authentication or a provider; cookie or token; MFA; password policy; lockout | A, P1 | Access design | ADR; `rules/security.md` | ASVS ch. 6 and 7; NIST SP 800-63B |
| 19 | Roles and data scope: which rows does each role see? Applied in the query and denied by default? | A, P1 | Permission matrix and a scope test per route | `docs/design/permissions.md` | ASVS ch. 8; OWASP API Security Top 10:2023, API1 |
| 20 | Adopt the three questions before exposing an endpoint: who may call it, which rows it sees, what goes to the audit log? | A, P1 | Gate for every route | `rules/api.md`; plan template | House rule |
| 21 | Audit log: which operations, which fields? Are exports and bulk loads audited? | A, P1 | Audit table from the first cycle | ADR; `rules/security.md` | ASVS ch. 16; OWASP Logging Cheat Sheet |
| 22 | Hard delete or soft delete with reason; retention and purge of temporary data | A, P1 | Data model | ADR; data design | House rule |
| 23 | Where secrets live; `.env.example`; does the app refuse to start with invalid configuration? | A, P1 | Startup validation | `rules/security.md`; README | 12-Factor III; OWASP Secrets Management Cheat Sheet |
| 24 | Real data outside production? Folders never to be read? Personal data in logs? | A, P1 | Forbidden paths and log rule | `CLAUDE.md`, "Data and security"; `permissions.deny` | ASVS 16.2.5 |
| 25 | Backups: frequency, tested restore, owner | E, P1; N at first deployment | First step before touching data | Repository `README.md`, operations section | `data-migration` skill |

## Security: practices
| # | Question | Applies | Decides | Written in | Source |
|---|---|---|---|---|---|
| 26 | Dependency audit at every close (production at zero?), exact versions, secret scanning | A, P1 | Fixed verification commands | `rules/dependencies.md` | OWASP Top 10:2025 A03; OpenSSF S2C2F |
| 27 | Security headers, CSP, CORS without `*`, API docs off in production | A, P2 | Server configuration | `rules/security.md` | ASVS 3.4; OWASP Secure Headers |
| 28 | Rate limit and body size limit; behind a proxy? | A, P2 | Where limits are counted and with which IP | `rules/security.md` | ASVS 2.4.1; API4:2023 |
| 29 | Session: token life, inactivity, maximum life, several tabs | A, P2 | Session parameters | `rules/security.md` | OWASP Session Management Cheat Sheet |

## Requests and API
| # | Question | Applies | Decides | Written in | Source |
|---|---|---|---|---|---|
| 30 | Contract: generated or written OpenAPI? How does the frontend learn about a schema change? | A, P1 | Contract test or generated types | `rules/api.md` | Fowler, *ContractTest* |
| 31 | Errors: business codes as a closed set, translated in one place, no technical detail, with a correlation id? | A, P1 | One error format | `rules/api.md` | RFC 9457; Nielsen, heuristic 9 |
| 32 | Validation at the edge: input model separate from the database model? Unknown fields rejected? Max lengths? | A, P1 | Base input schema | `rules/api.md` | ASVS ch. 2; API3:2023 |
| 33 | Lists: pagination, filters, search and sort always on the server; page cap; exception for closed catalogs | A, P1 | List pattern and indexes | `rules/api.md` | API4:2023 |
| 34 | Double submit and concurrency: idempotency, locking, response on conflict | A, P2 | Race tests with real connections | `rules/api.md` | House rule |
| 35 | API versioning, client timeouts and retries | A, P2 | Only if there are external consumers | `rules/api.md` | House rule |

## Data
| # | Question | Applies | Decides | Written in | Source |
|---|---|---|---|---|---|
| 36 | Migration tool; tested rollback; a migration that ran is never edited? History or a baseline needed? (E) | A, P1 | Schema change flow | `rules/data.md` | `data-migration` skill |
| 37 | Disposable, real test database; fictitious data; app role with least privilege | A, P1 | Test environment | `rules/testing.md` | `testing` skill |

## Way of working
| # | Question | Applies | Decides | Written in | Source |
|---|---|---|---|---|---|
| 38 | Strict TDD, test by test, or tests after? Adopt the per-layer criteria and the tests that are never reduced? | A, P1 | Testing rules | `CLAUDE.md`, "Way of working"; `rules/testing.md` | Beck (2003); *Test Desiderata* |
| 39 | Acceptance criteria as Given / When / Then or EARS; spec numbering | A, P1 | Spec template | `CLAUDE.md`, "Way of working" | North (2006); Mavin et al. (2009) |
| 40 | Fixed points of the risk table in this project (default: app actually starts, transactions, permissions and scope, existing data, affected screens) | A, P1 | Mandatory rows of every plan | Plan template | House rule |
| 41 | Verification commands per area; affected tests during each step and the full suite at verification | A, P1 | Definition of "ready for commit" | `CLAUDE.md`, "Verification"; `rules/` | Google, *Engineering Practices* |
| 42 | Git: branch flow, commit format, who runs git, one commit per green step or per cycle, AI traces, cloud sessions (commits only to the cycle branch) | A, P1 | Git rules and attribution | `rules/git.md`; `settings.json` | Conventional Commits 1.0.0; DORA, small batches |
| 48 | Pace: standard or fast? (numbered 48 so the other numbers keep their meaning; how to ask it: `interview.md`, "Pace") | A, P1 | How a cycle is built and reviewed outside the critical areas; planning is the same at both | `CLAUDE.md`, "Way of working", line `Pace:` | Boehm and Turner (2003): criticality is one of five factors that decide how much discipline fits; fixing a requirements problem after the system is built usually costs much more than fixing a coding error (Sommerville, 2015, ch. 4, requirements validation), so planning is not shortened; the two paces are a house rule |

## Quality, documentation and delivery
| # | Question | Applies | Decides | Written in | Source |
|---|---|---|---|---|---|
| 43 | Lint and strict types at zero from the start (N), or a baseline that only goes down (E)? | A, P1 | Close threshold | `rules/<area>.md` | `adoption-order.md` |
| 44 | Coverage: no minimum, coverage of the change, or a fixed threshold. One answer only | A, P1 | Avoids contradictory rules | ADR | Google Testing Blog (2020); Fowler, *TestCoverage* |
| 45 | Performance budgets (query under X ms with N rows, bundle size). How and when measured? | A, P2 | Measurement script and criterion | `rules/api.md` | House rule |
| 46 | Which documents exist, with which limits, and where decisions go so they do not end up in the status file. If there is no document structure, propose one; if there is, map it (`interview.md`, "Document structure") | A, P1 | Document map (`file-guide.md`) | `docs/README.md` | `file-guide.md`, "Why this structure" |
| 47 | Delivery: clean copy for the client, environments, who deploys, delivered manuals | A, P1 | Delivery mechanism; how to deploy and roll back | `rules/git.md`, "Delivery" and "Deployment and rollback" | 12-Factor V |

## Rules that admit no exception
Asked once, at the end of the interview, over a shortlist of P1 answers: "Which of these
can never be skipped?" For each one, enforce it with a mechanism
(permission deny rule, hook or test), not only text. Instructions are read, not
guaranteed; hooks and deny rules are deterministic (Anthropic, *Best practices for Claude
Code*), but they are local aids, not security boundaries: a deny rule on Read does not
stop a script from opening the file. Keep the enforced set small, three or four rules
(house rule).
