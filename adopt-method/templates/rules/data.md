---
paths:
  - "[migrations and models globs]"
---
# Data rules

Sources: [migration tool documentation]; `data-migration` skill.

- Every schema change is a migration with a tested rollback. A migration that already
  ran is never edited.
- Deletion: [hard | soft with reason]; retention: [rule].
- Changes on tables with data follow expand, migrate, contract.
- The application's database role has least privilege.
- Verify: [migrate up, down and up again on a disposable database].
