# NNN. Plan

- Spec: [spec.md](./spec.md)
- Status: draft | approved (YYYY-MM-DD)

## Reading done
Files and documentation read before planning (path or URL, and what was confirmed). No
claim in this plan rests on something not read.
- 

## Files
| File | Change |
|---|---|
|  |  |

## Steps
Small steps in dependency order. If there are more than about 10, split the cycle.
- [ ] 1. <step>. Covers: AC-1
  - Done when: <verifiable check>.

## Risks
Fixed rows first (house rule; remove only the ones that do not exist in the project),
then the specific risks of this change.

| ID | What is touched | What depends on it | What could break | How it is verified |
|---|---|---|---|---|
| R-1 | The app actually starts, in a clean process |  |  |  |
| R-2 | Transactions: rollback on error |  |  |  |
| R-3 | Permissions and data scope |  |  |  |
| R-4 | Existing data |  |  |  |
| R-5 | Affected screens |  |  |  |
| R-6 |  |  |  |  |

## Pending decisions
None | value or rule nobody has approved, who decides, and which step waits for it. A step
that depends on a pending decision does not start.

## Characterization tests (if touching code without reliable tests)
| ID | Current behavior pinned down | Justifies | File |
|---|---|---|---|

## Test list
| ID | Test (behavior) | Justifies | Layer |
|---|---|---|---|
| T-1 |  | AC-1 / R-1 | [layers agreed in the project] |

## Design
None | data, API, screen or permission changes, with the document of `docs/design/` they
update in this same cycle.

New or changed endpoints (`security` skill, three questions):
| Endpoint | Who may call it | Which rows it sees | What goes to the audit log |
|---|---|---|---|
|  |  |  |  |

Design patterns: present problem each one solves, and source.

## New dependencies
None | name, version, reason, Scorecard signals, license.

## Data migrations
None | see `data-migration/templates/migration-plan.md`.

## UI text (if there is a UI)
None | new or changed text (per language, if the project is multilingual).

## Verification
Everything step 7 must check besides the suite: commands of the touched areas, measured
budgets, and manual checks with device or environment (UI criteria: in a browser,
including a mobile width, if a browser tool is available).
- [ ] 
