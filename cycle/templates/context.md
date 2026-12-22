# NNN. Context

Written by the main session before calling the planner. It is everything the planner
will know about the conversation.

## Base commit
`<output of git rev-parse HEAD before any change>`

## Pace
`standard | fast`: the effective pace of this cycle. `standard` whenever the level is
full (critical area). Otherwise the owner's choice for this cycle or, without one, the
`Pace:` line of the project's instructions; `standard` if there is neither.

## The owner's request, in their words
> (copy it as written, not summarized)

## Goal
What the owner wants and why.

## Example of success
One concrete case from the intake, in the project's criteria format. Marked `said` or
`assumed`.

## Must never happen (full level)
- 

## Odd cases (full level)
- (cases the owner already knows are unusual, and what should happen in each)

## Terms to define (full level)
- <term> — <meaning the owner gave>

## Agreed
- 

## Assumed
- (proposals the owner has not confirmed, each with its reason; the planner may
  challenge them)

## Open questions
- (what the intake could not ask within its limit, or the owner could not answer; the
  planner turns the ones that change a criterion into `[NEEDS CLARIFICATION: …]`)

## Constraints
- (dates, compatibility, data, budget, what must not be touched)

## Ruled out
- (options considered and why not)

## Links
- Brief: [docs/ideas/NNN-topic.md, if the cycle comes from an idea]
- Debug log: [docs/debug/YYYY-MM-DD-topic.md, if the cycle fixes a bug]

## Skills that apply
- testing
- [security | data-migration, if applicable]
