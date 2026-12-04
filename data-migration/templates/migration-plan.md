# Migration plan

- Engine and version:
- Migration tool:
- Affected objects and approximate size:
- Character encoding and time zone:

## Phases
| Phase | Change | Compatible with the previous version | Deployment |
|---|---|---|---|
| Expand |  | Yes |  |
| Migrate |  | Yes |  |
| Contract |  | — |  |

## Locking
| Operation | Behavior per the engine's documentation | Blocks writes? | Window |
|---|---|---|---|

## Backup
- Backup command:
- Last tested restore (date and environment):

## Test data
- Source of the copy and how personal data was scrubbed:

## Rollback
- If it fails in the expand phase:
- If it fails in the migrate phase:
- Point of no return (after contracting):
- Rollback tested (date, environment):

## Validation
| Check | Before | After |
|---|---|---|
| Record count per table or collection |  |  |
| Checksum of key columns |  |  |
| Business query (totals, balances, counts by status) |  |  |
