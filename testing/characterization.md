# Characterization tests

Source: Feathers, *Working Effectively with Legacy Code* (2004), ch. 13.

A characterization test pins down **how the code behaves today**, even if nobody knows
whether that is correct. It lets you change the code knowing whether something broke.

## First: find a seam
If the code cannot run in a test (it calls the database, the network, the system clock),
look for a seam: a place to change that behavior without editing the code, for example
passing the dependency as a parameter (Feathers, ch. 4).

## When
Before modifying code without reliable tests, especially in the diagnosis hotspots.

## How
1. Pick the behavior the change will touch.
2. Write a test with an expected result you know is wrong, run it, and copy the actual
   result as the expected one.
3. Repeat with the cases the change may affect (limits, empty values, errors).
4. Name and tag each test as **characterization**, so current behavior is not mistaken
   for correct behavior.
5. If a characterization reveals a real bug: note it in the BACKLOG; do not fix it in the
   same change unless that is the goal.

## Afterwards
Once the behavior is understood and specified, the characterization is replaced by normal
tests tied to acceptance criteria.
