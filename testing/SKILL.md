---
name: testing
description: "Decide what to test and how, characterize legacy code and audit bloated suites. Use when building a test list, writing or reviewing tests, or cleaning up a suite."
---

# Testing

## Sources
- Beck, K. (2019). *Test Desiderata*.
- Winters, Manshreck and Wright (2020). *Software Engineering at Google*, ch. 11 to 14.
- Khorikov, V. (2020). *Unit Testing Principles, Practices, and Patterns*.
- Feathers, M. (2004). *Working Effectively with Legacy Code*, ch. 13 (characterization).
- Google Testing Blog (2020). *Code Coverage Best Practices*.
- Fowler, M. (2012). *TestCoverage*, martinfowler.com.
- Petrović, Ivanković, Fraser and Just (2021). *Practical Mutation Testing at Scale*,
  IEEE TSE (mutation testing on the diff).
- Savoia and Evans (2007), CRAP metric, original threshold 30; Martin, ub-mode (2026),
  stricter variant < 10. The owner chooses the threshold.
- Fowler, M. *ContractTest*, martinfowler.com (contracts between services).

Concrete tools (runner, coverage, mutation) are chosen per stack with the procedure in
`adopt-method/stack.md`.

## 1. Main rule
A test exists because it protects a behavior someone cares about. Every test is justified
by an acceptance criterion (`AC-n`) or a risk (`R-n`). A test is never written to raise
coverage.

## 2. What to test (Khorikov)
| Kind of code | What to do |
|---|---|
| Domain and algorithms (money, taxes, rules) | Unit tests, the bulk of them |
| Code that only coordinates (controllers, routes, views) | A few integration tests |
| Trivial (accessors, data structures, direct mappings) | Not tested |
| Complex and with many dependencies | Refactor before testing |

Always, when the change touches it: money, permissions, data isolation between users or
companies, idempotency, data migrations.

### Per layer: what each one proves
Adapt the layers to the project and write the result in `.claude/rules/testing.md`.

| Layer | What its tests prove | What they do not need to prove |
|---|---|---|
| Domain rules | Every rule and its limits, with literal values | Database, HTTP |
| Data access | Real queries on a real test database: filters, scope, constraints | Business rules already covered |
| API / routes | Status codes, error format, permission and scope per route, validation at the edge | Every rule variant |
| UI | Behavior the user sees: states, errors, what each role sees | Styles |
| End to end | The few critical journeys, start to finish | Edge cases |

### Never reduced (house rule)
When a suite is trimmed (`suite-audit.md`), these tests stay, for every area where they
apply: **permission** (denied without the role), **data scope** (another user's or
company's rows are not visible), **rollback** (an error mid-operation leaves nothing half
written) and **race** (two concurrent writes with real connections, if the area can have
them).

## 3. How to write it
- Every test meets Beck's properties (isolated, deterministic, fast, readable,
  behavioral and structure-insensitive).
- Behaviors, not methods (Google, ch. 12). A name that states the behavior.
- Given / When / Then. No logic in the test; literal values.
- State over interaction; test doubles only for uncontrolled external dependencies. The
  project's own database is tested for real when the stack allows it.
- One owning test per rule; variants parameterized.
- Deterministic: clock and randomness injected, no network dependency.
- A disposable test database, separate from development, with a guard that refuses to
  run against any other (house rule).

## 4. Scope and size
By scope, Google gives a very rough guide: 80% unit, 15% integration, 5% end-to-end
(ch. 11). Test data: built in the test or with factories; never production copies
without scrubbing personal data. Between frontend and backend, or between services, a
contract test catches when one side breaks the other (Fowler, *ContractTest*). **Large or
slow tests** (volume, performance) are tagged separately and do not run in the normal
suite; their latest result is kept as evidence with date and commit (Google, ch. 14).

### During a step and at verification
During a cycle, run the tests affected by each step; at verification (end of the cycle,
`cycle` step 7), the full suite. A step is
not green until its affected tests pass.

## 5. Coverage
- Measured on the lines of the change. Google: 60% acceptable, 75% commendable, 90%
  exemplary for the project; per commit, 90% as a floor and 99% reasonable; there is no
  universal ideal number, and legacy code improves gradually (2020).
- "Total coverage never goes down" is a project convention, to be decided with an ADR.
- Fowler expects high values from well-designed tests and distrusts requiring 100%.
- Coverage points at gaps; it does not justify tests.

## 6. Report-only checks
Mutation testing on the diff in critical modules, complexity (CRAP), duplication. A
finding is resolved by splitting, deleting code or proposing a criterion; never with an
automatic test.

## 7. Existing code
- Before modifying code without reliable tests: **characterization tests**
  (`characterization.md`).
- To clean up a bloated suite: **audit** (`suite-audit.md`).

## 8. Warning signs
- Change detectors: tests that copy configuration or lists from the code verbatim.
- Nearly identical tests → parameterize.
- Breaks on refactoring without behavior change → implementation test.
- Nobody knows what it protects → delete. Flaky → fix or delete in the same cycle.

## 9. Reviewing the list
The code reviewer applies sections 1 to 4 and 8; the goldfish only checks what
`goldfish.md` lists. Also: each test's layer is the
lowest one that verifies the behavior.
