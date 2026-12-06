# Adoption order in an existing project

From cheapest and safest to most expensive. Adjusted to the owner's goals.

The diagnosis is already done (phase 2); this list orders what comes after it.

1. **Safety net:** backup with a tested restore; `CLAUDE.md`, project status and BACKLOG.
2. **Git:** rules, branch protection on the server if the plan allows it, local lock if
   requested.
3. **Retroactive ADRs** for current decisions.
4. **Cycle** (`cycle` skill) for new changes only.
5. **Testing** (`testing` skill): audit the suite; characterize each further hotspot
   before touching it.
6. **Security and users** (`security` skill).
7. **Dependencies** (`templates/dependencies.md`), if adopted.
8. **Structure** (`architecture.md`), piece by piece, only if decided.
9. **Report-only checks:** mutation, complexity, duplication.

After adoption closes, the **foundation cycle** is the first BACKLOG item
(`SKILL.md`, phase 6).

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
