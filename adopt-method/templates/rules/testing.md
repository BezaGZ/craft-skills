---
paths:
  - "[test globs]"
---
# Testing rules

Sources: `testing` skill; Beck, *Test-Driven Development* (2003).

- Practice: [strict TDD | test by test | tests after].
- Database: real, disposable, fictitious data. Never a copy of production.
- Per layer, what each one tests: see the table in the `testing` skill; adapted here:
  [layers of this project].
- Never reduced or skipped: permission, data scope, rollback on error, concurrent
  write (when the area exists).
- During a step: affected tests [command]. At verification (end of the cycle): full
  suite [command].
