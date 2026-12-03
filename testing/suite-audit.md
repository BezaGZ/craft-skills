# Auditing an existing suite

Goal: remove what protects nothing without losing what does. Nothing is deleted blindly.

## 1. Measure (without modifying)
- Duration per test and flaky tests.
- What each test covers (per-test coverage, if the stack's tool allows it).
- Mutation testing on critical or candidate modules, if time allows.
- Where tests are cited outside the code (manuals, specs, tools).

## 2. Classify
| Class | Action |
|---|---|
| Protects an important rule, permission or integration | Keep |
| Variants of the same rule | Merge with parameterization |
| Trivial code | Delete |
| Change detector (verbatim copy) | Delete or rewrite as behavior |
| Implementation test | Rewrite or delete |
| Repeats exactly what another covers | Delete |
| Large or slow without reason | Reduce the volume or tag as a large test |
| Nobody knows what it protects | Delete |

## 3. Conditions to delete or merge
- It is not the only test covering a business rule, a validation or a permission.
- Nothing imports or cites it, or the citation is adjusted in the same change.
- The suite stays green; if mutation is measured, the score does not drop.

## 4. Apply in batches
Proposal (table: test, class, evidence, source) → owner's approval → apply → validate →
hand the commit commands to the owner (`delivery` skill). The repository is never left
red between batches.

## 5. Change the rule that bloated the suite
If there is a fixed total-coverage requirement (for example 100%), propose replacing it
with coverage of the change (Google Testing Blog, 2020) through an ADR. First check
whether a contract or the delivered documentation promises it.
