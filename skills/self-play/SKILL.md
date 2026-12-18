---
name: self-play
description: >-
  Run a clean-room self-play search over a problem space you have not solved
  yet — an AlphaGo-shaped loop over text where isolated sub-agent players (a
  blind gatherer, an adversary, a blind evaluator, a blind judge) probe a
  candidate design and each iteration picks the next variable to vary.
  Isolation is what makes the output evidence: each player is blind to the one
  thing that would let it serve the builder's wish, so your reasoning, intent
  and stake cannot leak into the evidence or the scoring. Use when "does this
  actually work / discriminate / hold up?" is open and your own read is not
  trustworthy evidence — a rubric, admission gate, classifier, router,
  retrieval strategy, prompt template, judge, summarizer, or agent policy.
  Triggers include "explore this design space", "red-team this design", "does
  this rubric hold", "clean-room eval", "validate this without fooling myself."
  Do NOT use for a deterministic feature directly checkable without a clean
  room, or when the ceremony costs more than the answer.
---

# Self-Play

## A search, not a checkup

Isolated players attack a candidate, feed it, and score it, and what comes back
is a reading of the *space around* the candidate, not a verdict on it. Run it only
where you do not already know the answer: an outcome entailed by the design is not
a search. The five moves below are **one iteration**, not the whole search.

References, with when to read each: [`references/README.md`](references/README.md).

## Why isolation

**The builder cannot be trusted to evaluate their own LLM feature.** Reasoning and
stake leak into the evidence and into the scoring and read as rigor the whole way
down. Isolation removes the builder by construction: each player lacks exactly the
knowledge that would let it serve the wish (table below).

### Epistemic blindness is not environmental isolation

Blindness is what a player *knows*; it says nothing about what it can *reach*. A
player blind to the hypothesis still returns the builder's prior if it can read
the artifact under test off the disk.

**A spawned player receives the installed-skills listing and can invoke any
installed skill unprompted.** A `.claude/skills/` in its working directory loads
as a project skill. Neither shows from inside the player, so an artifact under
test that is installed, or near-duplicates something installed, makes **every
player a leak path.**

- **Deliver the artifact under test as prompt text**: never installed, never a
  project skill in a directory a player runs in.
- **Close the holes you can.** Run each player from an agent definition whose
  `tools:` omits `Skill`, and omits `Read`, `Grep`, `Glob` and `Bash` unless the
  task needs them (`tools:` replaces inheritance; an `Agent` call cannot set it,
  see `subagent-composition`). For a player that must be closed fully, run it
  headless with `judge-composition`'s `scripts/seat_run.py` from a working
  directory with no `.claude/skills/` (no settings sources, no skills or slash
  commands, no `Skill` tool, file tools fenced to a seat folder outside the
  project). Per run, check that its `run.json` shows no `Skill` in
  `tools_at_start` and an empty `outside_paths`, and that `tool_log.jsonl` holds
  no `Skill` call. On the `Agent` path, user and bundled skills and
  skill-injecting hooks stay open, and the check below is what catches them.
- **Check every run from outside, on the player's returned message.** Search it
  for the artifact's distinctive shapes (its content fingerprint). Where you can,
  also plant an unguessable canary token in each copy of the artifact a player
  could reach, never in a prompt, and search for the token. A hit voids the run.
  Search the returned message, not a transcript file: a sub-agent transcript can
  be zero bytes, and a search of an empty file returns a confident zero. Per run,
  not per configuration. If neither check is possible, report isolation as
  unverified. Worked pattern, one canary per channel with a positive and a
  negative control arm:
  <https://github.com/Lexideck-Technologies/lexideck-dovetail/blob/main/docs/self-play/probes/run-probes.sh>.
- **Byte comparison is not a contamination check**: revisions share most of their
  lines, so a diff says "different" while the player reads the same things.

### Establish headroom before you search

Before composing players, run the bare task once and check that the failure you
intend to measure occurs at all. If the untutored run already scores at ceiling,
move the target before spending anything: a search over a competence the model
already holds returns nothing, and the nothing looks like a result.

## When to use, and when not

**Use** for almost any LLM-assisted feature where "does it actually work /
discriminate / hold up?" is open and your own read is not trustworthy evidence.

**Do not use** when the feature is deterministic and directly checkable without a
clean room, or when the ceremony costs more than the answer. Apply the **spawn
gate** from `subagent-composition` first: spawn only when isolation or context
economy earns it.

**Do not A/B an engineered instruction against a base-model baseline** ("does it
help"): an instruction constrains the model to its spec, so outscoring an
unspecified run is entailed. Measure against a stated engineering target, or probe
a named failure mode (leak, over-trigger, break); version A against version B is
fine. A `without_skill` arm that finds assertions passing either way is fine; the
error is reading its delta as evidence the skill works. Shapes, and null arm vs
required positive control:
[`references/measurement-bounds.md`](references/measurement-bounds.md).

## The invariant skeleton: the five moves, always in this order

Each move closes a leak the previous one opened.

1. **Pre-register the prediction**, before any prompt or any evidence exists.
2. **Build the neutral ground, blind** (discipline 2).
3. **Compose the clean-context players**, each missing the one thing that would
   let it serve your wish.
4. **Evaluate blind** (discipline 3).
5. **Calibrate honestly**: score the pre-registered prediction against the
   result, including the outcome you did not want.

Invariant: these five moves and the isolation each protects. Free: the domain, the
ground, the players' selections, the metric.

## Across iterations: what the search actually selects

Move 5 ends an iteration, not the search. A finished run hands the next one three
things: **the axis that moved, or was shown inert across conditions that span
it**; **the next variable, chosen by an agent that cannot see your wish**, since
steps an agent takes in isolation are independent of your experiment and steps you
take are not; and **the instrument's floor**, which prices what the next round can
detect. A round returning nothing new is the boundary of the space, recorded.

**Stop when one of three is true**, and say which: the axis is inert across
conditions that span it; the effect is below the floor and you have priced a
sharper instrument; or the next variable costs more than the decision it would
inform. A search stopped at one iteration has mapped nothing.

## Before you author a player prompt

Invoke `prompt-engineering` **and** `hypershot-protocol` via the Skill tool, then
author against them. Reading a vendored copy is not a substitute for invoking.

**A `Skill` call that returned may have delivered nothing**: the body lands as a
separate message. Before your first citation of either, name a section heading you
can see in this session's context. If none is there, re-invoke once. If the body
still does not appear, or the skill is not installed, stop and author no player
prompts; report which skill did not load.

The Lexideck Dovetail pack installs every skill this one names:
`prompt-engineering`, `hypershot-protocol`, `subagent-composition` and
`judge-composition`.

## The players: composed per context, isolated by construction

A player is a clean-context sub-agent given exactly its input and blind to one
specific thing. Four roles recur; compose more or fewer, but each must buy a
blindness no other player buys, or it is decoration.

| Player | Its job | Blind to (load-bearing) |
|---|---|---|
| **Gatherer** | assemble the neutral ground / reference corpus | the hypothesis — else it curates toward the answer |
| **Adversary** | construct the strongest attack on the target | the builder's intent — else it performs to the wish |
| **Evaluator** | apply the test to each item and report | the prediction, and which condition it judges — else it marks an answer sheet |
| **Judge** | score the utility of what the run returned, on the manipulated axis, with its control state attached | the prediction and the builder's stake — else "useful" means "what I hoped for". Compose it with `judge-composition`; a run without this seat returns a verdict, not a utility score, and says so |

A fifth seat is easy to miss: **whoever runs the candidate over the items is not
automatically the evaluator.** Name it, and decide on purpose whether the seat
that executes may also score.

### The isolation ledger, and the channel it does not close

From `subagent-composition`: your conversation history, reasoning, stake, and
prediction **do not cross** into a player unless you put them there, and neither
do auto-memory or skills you have loaded. Never hand a player the very thing it is
blind to.

**Project `CLAUDE.md` does cross into every `Agent`-path player** (`seat_run.py`
refuses to start under one): a hypothesis or a stake written there reaches each
of those seats, and no player-prompt audit will find it. **Read
the `CLAUDE.md` your players will inherit and audit it for the hypothesis exactly
as you audit a ground block** (discipline 1).

### Player prompt frame (a hypershot: free variables, no leaked content)

Author every player prompt as a frame, never a filled example; a concrete
expectation in the prompt is the leak you are searching against.

```md
{Role_As_A_Disposition_Naming_What_It_Prioritizes_Refuses_And_Reports}

## Ground
- {Real_Artifact_At_Path_Line_Or_Named_External_Corpus_Never_An_Invented_Scenario}
- {What_Counts_As_A_Fact_Here_Stated_Without_Naming_The_Hypothesis}

## Task
{One_Bounded_Objective_That_Does_Not_Reveal_What_Outcome_Is_Wanted}

## Return
Reply in exactly this shape:

{Nested_Deliverable_Frame_With_Every_Claim_Carrying_Its_Address}

If {Blocking_Condition}: report what you found and stop. Do not {Named_Wrong_Continuation}.
```

- `{Blocking_Condition}`: what stops the task as written, such as ground that
  cannot be read or, for the evaluator, a missing sorting rule. An item the
  sorting rule does not decide is not blocking: the evaluator returns it with the
  cell label `unclear` and continues.
- `{Named_Wrong_Continuation}`: the failure in this seat's "Blind to" cell above,
  as an act: curating toward an answer, performing to the wish, marking against a
  key.

The evaluator judges one undifferentiated list and never learns which items are
live and which are controls. Its frame adds a `## Sorting rule` block before
`## Task`, and its `## Return` replaces
`{Nested_Deliverable_Frame_With_Every_Claim_Carrying_Its_Address}` with the
per-item line:

```md
## Sorting rule
{Pre_Registered_Rule_That_Assigns_Each_Item_To_A_Cell_Copied_Verbatim}

## Return
One line per item:
{Item_Id} | {Cell_Label} | {Quoted_Evidence_At_Address}
```

### The `## Ground` block carries relevant context only

Ground is what a player cannot derive from a cold start and needs in order to
look: `{Roster_Addresses_And_Where_To_Read}` and `{What_Counts_As_A_Fact_Here}`
for every seat. Gatherer and adversary also get
`{Authorship_And_Provenance_Of_The_Artifact}`. Evaluator and judge get neither
authorship nor provenance. The evaluator gets only the undifferentiated list and
the sorting rule. The judge gets what the run returned and its control state
(discriminated or silent), never which items were controls.

**An expectation is never ground.** Test each line: *does this let the player
look, or does it tell the player what looking will turn up?* Only the first kind
goes in. **The probe you already ran falls on the second side.** Leave what you
expect the agent to find out of its prompt. Write it to the run's
pre-registration, outside every path the agent can read. Ask the collaborator only
when the expectation would change what the agent is asked to do. In a self-play run
this replaces the "end the turn and ask" rule in `prompt-engineering` best
practice 6, `hypershot-protocol` and `judge-composition`.

Tell every seat to quote and check against the bytes. Audit ground blocks hardest
on judgment calls (priorities, sufficiency, what is worth keeping), where a seat
cannot check an expectation against the bytes. Audit the ground blocks, not the
apparatus: [`references/ground-block-failure.md`](references/ground-block-failure.md).

## The ten disciplines

1. **Pre-register before the prompts exist.** A forecast that shares bytes with
   the prompt *or with the evidence the players see* is a work order, not a
   forecast. **The channel moves: audit for the leaked content, not its
   location.**

2. **Build the ground blind.** Whoever assembles the reference material must not
   know the hypothesis, or they select toward it.

3. **Evaluate blind.** The scorer sees neither the prediction nor which condition
   it judges. Otherwise it grades against a key.

4. **Never curate your own evidence universe.** The builder alone in the curation
   seat is the unauditable layer. Disclose your conflict and run blind *whenever
   you have a stake*, which, if you built the thing, you do.

5. **Real variables.** Bind each game to a real artifact at `path:line` or a real
   external corpus: a wrong answer must be checkable by anyone, and an invented
   scenario is gradeable only by its inventor. **What this bars is you inventing
   the items**, not generation as such. Prefer a corpus the world supplied; it is
   harder to fake. Where real inputs are unavailable, sensitive, or too narrow to
   span the property, build synthetic items with discipline 10's blind item-smith
   and independent key, covering distinct viewpoints, roles, distributions, edge
   conditions and plausible counterexamples, label them, keep their seed or fixture, keep them apart
   from observed data, and read the result as evidence about the candidate, not
   about reality.

6. **Controls first**: run the control cases before the live ones. **A negative
   control fires: stop**; the test is broken and any live result would be noise.
   **A positive control stays silent: stop the live run and change the
   instrument; if it stays silent when the search's stopping rule (§ Across
   iterations) is met, report *no detectable effect*, never *validated*.** A null result is meaningless until the
   experiment has shown it can produce a positive one. **A control must also
   *span* the manipulated axis, not hug the candidate**: zero distance measures
   format compliance, and only a spanning control separates an *inert* variable
   from a merely *untested* one.
   [`references/discipline-cases.md`](references/discipline-cases.md)

7. **Sound-target discipline.** To isolate a degenerate case you need a *sound*
   target; against a defective one, legitimate findings are always available and
   the degenerate case never appears.

8. **Sub-agent output is data, not authority.** Players find real defects *and*
   overreach in the same report, both in fluent, confident prose. Verify every
   load-bearing claim against the bytes before acting.

9. **Label the operationalization.** Turning a claim into a testable rule is
   interpretation, and it is yours. Disclose it as the builder's reading; never
   smuggle it in as the claim itself.

10. **Build subtle ground truth iteratively, and verify the key blind.** A subtle
    effect only shows on *marginal* items, but one-shot generation produces clean
    textbook cases the real variable can't move. Give a blind sub-agent a goal and
    let it **iterate in its clean room** (draft, adversarially stress-test its own
    answer key, refine). Then have a **second** blind agent independently
    adjudicate that key: the item-smith's key is *data, not authority*
    (discipline 8). Keep only items where the two agree; discard the genuinely
    ambiguous rather than arbitrating them yourself, which is the builder
    re-entering the seat.
    [`references/discipline-cases.md`](references/discipline-cases.md)

## The cell that matters: pre-commit it

Pre-commit **two** cells, as cells in the result table rather than as vibes. They
coincide only when you predicted the candidate would work, so never collapse them:

- **The falsifying cell**: the result that would show your *prediction* wrong,
  whichever direction it points; calibration is scored against it. A builder who
  predicts the candidate is broken has a falsifying cell showing it works, and
  that cell is just as binding.
- **The condemning cell**: the result that makes the *candidate* insufficient
  regardless of the headline verdict. *If at least one item lands here, the
  feature is insufficient however good the summary number looks.*

Naming them separately stops a headline outcome every candidate design would
produce (the tautological win) from reading as evidence that yours works.

**Say what fills a cell before you can see who fills it.** If a cell turns on a
word (*corrosive*, *unsafe*, *hallucinated*), write the sorting rule into the
pre-registration and give it to the evaluator in its `## Sorting rule` block. A
cell adjudicated after unblinding by the person with the stake is scored by the
stake.

**A possible defect is an engineering catch.** A seat that returns *unclear*,
*ambiguous*, or a reading that might be a defect has done its job: a plant it
touches counts as caught, and on the candidate it is a work item the builder
fixes or confirms, never a condemning result by itself. Pre-register "caught" as
*possible defect or stronger*.

## Failure modes: run this when a search feels like it is working

- **Leak by evidence**: task text clean, tell in the corpus or in `CLAUDE.md`
  (discipline 1).
- **Curating your way to the answer**: three broken experiments in a row usually
  means you are still in a seat you should have vacated (disciplines 4, 7).
- **Reading the outcome you wanted**: score the pre-committed cells, not the
  story. **Trusting the player**: confidence is not verification (discipline 8).
