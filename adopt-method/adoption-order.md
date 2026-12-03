# Adoption order in an existing project

From cheapest and safest to most expensive. Adjusted to the owner's goals.

1. **Safety net:** backup with a tested restore; `CLAUDE.md`, project status and BACKLOG.
2. **Diagnosis** (`diagnosis.md`).
3. **Git:** rules, branch protection on the server if the plan allows it, local lock if
   requested.
4. **Retroactive ADRs** for current decisions.
5. **Cycle** (`cycle` skill) for new changes only.
6. **Testing** (`testing` skill): characterize hotspots before touching them; then audit
   the suite.
7. **Migration baseline** (`data-migration` skill) before any data change.
8. **Security and users** (`security` skill).
9. **Dependencies** (`templates/dependencies.md`), if adopted.
10. **Structure** (`architecture.md`), piece by piece, only if decided.
11. **Report-only checks:** mutation, complexity, duplication.

## Ratchet (do not stop the project)
House conventions of the method, to be confirmed with an ADR:
- New rules apply to new or modified code, not to everything at once.
- Linters with a baseline of existing errors; the count may only go down.
- Coverage on the change. Google gives 90% as a floor and 99% as reasonable per commit,
  and gradual improvement in legacy code (Google Testing Blog, *Code Coverage Best
  Practices*, 2020).
- Boy Scout Rule (Martin, *Clean Code*, 2008, ch. 1): leave what you touch better.

Sources for the order: Fowler, *Strangler Fig*; Feathers (2004).

| Piece | Effort |
|---|---|
| CLAUDE.md, status, BACKLOG, ADRs | Low |
| Local git lock | Low |
| Delivery assistant | Low |
| Cycle with spec, plan and reviewer | Medium |
| Testing method and audit | Medium |
| Dependency policy | Medium |
| Domain-oriented structure | High |
