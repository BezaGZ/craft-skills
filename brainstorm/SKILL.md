---
name: brainstorm
description: "Turn a vague idea into an approved brief before any spec: the why, success, appetite, approaches and first cycles. Use for a new product, module or feature whose why or scope is unclear."
---

# Brainstorm

## Sources
- Vincent, J. *brainstorming*, in *superpowers*, github.com/obra/superpowers (MIT;
  notice in `NOTICE-superpowers`). Adapted from it: looking before asking, open
  questions before options, playing back in parts, laying out approaches, anti-goals and
  the spike.
- Sommerville, I. (2015). *Software Engineering*, 10th ed., ch. 4 (requirements
  elicitation and analysis).
- Wiegers, K. and Beatty, J. (2013). *Software Requirements*, 3rd ed., Microsoft Press,
  ch. 5 "Establishing the business requirements" (vision and scope).
- Singer, R. (2019). *Shape Up*, Basecamp, basecamp.com/shapeup (appetite, rabbit holes,
  and no-gos: what is deliberately left out).

House rules, with no external source: the brief template, its location, the handoff to
`cycle`, and keeping a spike out of the repository.

## When
- An idea that is not yet a task: a new product, a module, a feature whose purpose,
  users or limits are still open.
- Not for a clear task (go to `cycle`) or a bug (go to `debugging`).
- If the owner says "just start", this skill ends: state the main technical choices in
  one line each and continue with `cycle`.

## Rules
1. **The owner decides.** Nothing is built until the brief is approved, except a spike
   the owner agrees to (below).
2. **Look before asking.** Read the project, its instructions, the BACKLOG, the decisions
   and what the owner pointed to. Never ask what the project already answers.
3. **One question at a time**, and only if the answer changes what gets built. Otherwise,
   state your call and its reason as a proposal the owner can correct.
4. **Open questions first.** Until the why is known, ask without options; the owner's own
   words carry the intent. Once it is known, decisions with nameable choices get 2 to 4
   options, the recommended one first, each with its trade-off.
5. **Claims about the market, a law or a technology carry a source**, or are marked "not
   verified".
6. Plain language in the owner's language; no process jargon.

## Steps
1. **First message.** If the owner already described the idea: say it back in your own
   words in about 200 words (what, for whom, why), plus what you found in the project
   that bears on it (a constraint, a conflict, a cheaper path). Then, if the why is not
   stated, one open question about it. If the idea is barely described: one open question
   about the biggest open point, and what its answer would change.
2. **Conversation.** Territory to cover, not a script to read out:
   - the problem and who has it; why now;
   - what success looks like, and how it would be noticed;
   - goals; what is deliberately left out (no-gos, Shape Up); anti-goals: what would
     make it a failure even if it works (superpowers);
   - **appetite**: how much time or money it is worth, fixed, with the scope adjusting
     to it (Shape Up);
   - what exists today, what was tried, examples liked or disliked elsewhere;
   - constraints: deadline, budget, data, laws, devices, who maintains it.
   Build each question on the last answer. Look things up when that helps (the project,
   the web) and say what you found.
3. **Play back in parts.** As soon as one part is understood (who it serves, how one
   piece behaves), describe it back briefly. What the owner said goes in as theirs; what
   you filled in goes in as a proposal with its reason. Ask what is wrong or missing.
4. **Approaches.** Once the what and the why are clear: 2 or 3 real ways to build it,
   with what each trades off, grounded in what the project already uses. Recommend one
   and say why. If there is only one sensible way, say so and why the others do not
   fit. The owner picks.
5. **Rabbit holes.** Name the parts most likely to blow up the time (unknown technology,
   integrations, data quality) and how each is limited or left out.
6. **Brief.** Show the brief from `templates/brief.md` in the conversation (short for a
   small idea, complete for a product). When the owner approves it, write it to
   `docs/ideas/NNN-topic.md` in one step, with status `approved (YYYY-MM-DD)`. If there is no repository yet (a new product),
   write it where the owner says; `adopt-method` moves it to `docs/ideas/`.
7. **Handoff.** With the owner's approval, the main session adds each first cycle of the
   brief to the BACKLOG and its open questions to `docs/questions.md`. If the project is
   not adopted yet, `adopt-method` does it when it closes. When a cycle starts, its
   `context.md` links the brief instead of repeating it.

## Spike
When building something small is the cheapest way to learn (does this library do it, how
does this screen feel), offer a spike. It is throwaway: in a folder outside the
repository, or one listed in `.gitignore`, so it is never committed; no tests, no
review. What it taught goes back into the conversation and the brief.
