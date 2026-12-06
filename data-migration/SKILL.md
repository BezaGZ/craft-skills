---
name: data-migration
description: "Safe schema and data changes: baseline, expand-migrate-contract, tested backup, locking cost and validation. Use when planning or reviewing any database change."
---

# Data migration

## Sources
- Sato, D. (2014). *ParallelChange*. martinfowler.com/bliki/ParallelChange.html
- Sadalage, P. and Fowler, M. (2016). *Evolutionary Database Design*.
  martinfowler.com/articles/evodb.html
- Ambler, S. and Sadalage, P. (2006). *Refactoring Databases*. Addison-Wesley (catalog of
  database refactorings with their transition period).
- DORA. *Database change management*. dora.dev/capabilities/database-change-management
- Official documentation of the project's database engine and migration tool (look it up
  with `adopt-method/stack.md`). Examples of what to look for: in MySQL, DDL statements
  cause an implicit commit; Alembic autogenerate does not detect renames and generates
  them as drop and create.

This skill assumes a relational database. For other engines, the phases and validation
apply, and the rest is looked up in the engine's documentation.

## Questions first
- Engine and version; size of what is affected; relationships and triggers.
- Is there a migration history, or was the schema changed by hand?
- Is there a maintenance window? Users at that time?
- Backup and last tested restore? Test environment with similar data?
- Character encoding and time zone of the database and of the application?

The agent cannot see production. The owner is the source for its schema, sizes, triggers
and encoding: hand over a read-only command to export the schema (no data), from the
engine's documentation, and ask for the output. What the owner cannot provide is written
as "not available" in the risk table of the plan.

## Rules
1. **Every change is a versioned migration** in the repository (Sadalage and Fowler).
2. **Baseline first:** if the schema has no history, record the current one as the
   initial version and compare environments before changing anything (house rule, not
   verified; check how the stack's tool does it).
3. **Backup with a tested restore** before every production migration (house rule, not
   verified). Reason: if the engine does not make schema changes transactional, a
   migration that fails halfway does not undo itself.
4. **Incompatible changes in three phases** (Parallel Change; Ambler and Sadalage call
   them refactorings with a transition period):
   expand (add the new, compatible with the previous version) → migrate (copy data; the
   application writes to both or reads from the new) → contract (remove the old once
   nothing uses it). Each phase is a deployment.
5. **Know the locking cost** of each operation from the engine's documentation.
   Operations that block writes go in a maintenance window.
6. **Review by hand** every automatically generated migration, and **test the rollback
   of every reversible migration** in a disposable database, not only write it; for
   irreversible ones, the tested restore is the rollback (house rule; see also Humble and
   Farley, *Continuous Delivery*, 2010, ch. 12 — to verify).
7. **Test against production-like data scrubbed of personal data** before production
   (DORA).
8. **Data scripts that can be re-run:** if interrupted, running them again does not
   duplicate or corrupt anything (house rule, not verified).

## Validation after migrating
See the table in `templates/migration-plan.md`, plus the characterization tests of the
affected screens or services (`testing` skill).
