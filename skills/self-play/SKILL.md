---
name: self-play
description: "Run a clean-room self-play search over a problem space you have not solved yet: an AlphaGo-shaped loop over text where isolated sub-agent players (a blind gatherer, an adversary, a blind evaluator, a blind judge) probe a candidate design and each iteration picks the next variable to vary. Isolation is what makes the output evidence: each player is blind to the one thing that would let it serve the builder's wish, so your reasoning, intent and stake cannot leak into the evidence or the scoring. Use when 'does this actually work / discriminate / hold up?' is open and your own read is not trustworthy evidence (a rubric, admission gate, classifier, router, retrieval strategy, prompt template, judge, summarizer, or agent policy). Triggers include 'explore this design space', 'red-team this design', 'does this rubric hold', 'clean-room eval', 'validate this without fooling myself'. Do NOT use for a deterministic feature directly checkable without a clean room, or when the ceremony costs more than the answer."
---

# Self-Play

## Search, Not Checkup

Isolated players attack, feed, and score a candidate so what returns maps the space around the candidate, not a rubber stamp. Run only where the answer is genuinely open; an outcome entailed by the design is not a search. The five moves below are one iteration. References and when to read each: [references/README.md](references/README.md).

## Isolation and Headroom

The builder cannot safely evaluate their own LLM feature: reasoning and stake leak into evidence and scoring. Epistemic blindness (what a player knows) is not environmental isolation (what it can reach).

A spawned player sees the installed-skills listing and can invoke any installed skill unprompted; a .claude/skills/ in its cwd loads as a project skill.
- Deliver the artifact under test as prompt text (never installed in a directory a player runs in).
- Close reachable holes: omit Skill (and Read/Grep/Glob/Bash unless needed) from the agent definition's tools:. For full closure, run headless via judge-composition's scripts/seat_run.py outside any .claude/skills/ directory. Check run.json (no Skill in tools_at_start, empty outside_paths) and tool_log.jsonl (no Skill call).
- Check every returned message from outside (never an empty transcript file) for the artifact's content fingerprint and, where possible, an unguessable canary planted only in reachable copies. Any hit voids the run. If neither check is possible, mark isolation unverified. Worked pattern: https://github.com/Lexideck-Technologies/lexideck-dovetail/blob/main/docs/self-play/probes/run-probes.sh.
- Byte diffing is not a contamination check.

Headroom check: run the bare task once before composing players. If an untutored run already hits ceiling, move the target first.

## When Not to Use

Skip when deterministic and directly checkable without a clean room, or when ceremony exceeds value (apply subagent-composition Spawn Gate first). Do not A/B an engineered instruction against an unspecified base-model baseline to prove "it helps": outscoring no spec is entailed. Measure against a stated target, probe a named failure mode, or compare version A vs B ([references/measurement-bounds.md](references/measurement-bounds.md)).

## Five Invariant Moves (Fixed Order)

Each move closes a leak the prior one opened:
1. Pre-register the prediction before prompts or evidence exist.
2. Build neutral ground blind (discipline 2).
3. Compose clean-context players, each blind to what would let it serve your wish.
4. Evaluate blind (discipline 3).
5. Calibrate honestly: score the pre-registered prediction against results, including unwelcome ones.

Across iterations, carry forward: the axis that moved (or stayed inert), the next variable chosen by an agent blind to your wish, and the instrument floor. Stop when one holds (state which): axis is inert across spanning conditions; effect falls below floor after pricing a sharper instrument; or next variable costs more than the decision.

## Authoring Gate

Before authoring player prompts, invoke prompt-engineering and hypershot-protocol via the Skill tool (reading a vendored copy is not invoking). Confirm each body arrived by naming a visible section heading; if missing, re-invoke once, else stop and report which failed. Dovetail installs all four linked skills: prompt-engineering, hypershot-protocol, subagent-composition, judge-composition.

## Players

Each seat must buy a blindness no other seat buys:

| Player | Job | Blind to (load-bearing) |
| --- | --- | --- |
| Gatherer | Assemble neutral ground / corpus | Hypothesis (else curates toward answer) |
| Adversary | Strongest attack on target | Builder intent (else performs to wish) |
| Evaluator | Apply test per item and report | Prediction and condition (else marks key) |
| Judge | Score utility on manipulated axis with control state | Prediction and builder stake (compose via judge-composition; otherwise report verdict only) |

Decide deliberately whether the executor seat may also score (often a fifth seat). Audit project CLAUDE.md as rigorously as a ground block: it crosses into every Agent-path player (seat_run.py refuses to run under one).

## Player Prompt Frame (Hypershot)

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

Missing/unreadable ground or missing sorting rule is blocking; an item the sorting rule leaves undecided returns cell label unclear and continues. Named_Wrong_Continuation names that seat's "Blind to" failure as an act.

For the Evaluator (undifferentiated list, never live vs control labels), insert Sorting rule before Task and return one line per item:

```md
## Sorting rule
{Pre_Registered_Rule_That_Assigns_Each_Item_To_A_Cell_Copied_Verbatim}

## Return
One line per item:
{Item_Id} | {Cell_Label} | {Quoted_Evidence_At_Address}
```

Ground block discipline: carry only what lets a cold seat look (addresses, what counts as a fact; Gatherer/Adversary also get authorship/provenance; Evaluator/Judge get neither). Expectations and prior probes belong in pre-registration, never prompts. Test every line: does this let the player look, or tell it what looking finds? Ask the collaborator only when an expectation changes what the player is asked to do. Check quotes against bytes ([references/ground-block-failure.md](references/ground-block-failure.md)).

## Ten Disciplines

1. Pre-register before prompts exist; audit for leaked content, not location.
2. Build ground blind to the hypothesis.
3. Evaluate blind to prediction and condition.
4. Never curate your own evidence universe; disclose stake and run blind.
5. Real variables at path:line or real corpus. Where unavailable/sensitive/narrow, build synthetic items with discipline 10's blind item-smith and independent key, labeled with seed/fixture, separate from observed data.
6. Controls first: negative control firing stops the run; positive control staying silent stops the run and requires a sharper instrument (report no detectable effect, never validated). Controls must span the manipulated axis ([references/discipline-cases.md](references/discipline-cases.md)).
7. Sound-target discipline: isolate degenerate cases against a sound target.
8. Sub-agent output is data, not authority; verify load-bearing claims against bytes.
9. Label the operationalization as the builder's interpretation, never the claim itself.
10. Build subtle ground truth iteratively in a clean room (draft, stress-test key, refine), then have a second blind agent adjudicate the key independently; keep only agreements ([references/discipline-cases.md](references/discipline-cases.md)).

## Pre-Committed Cells

Name two distinct table cells before seeing results:
- Falsifying cell: outcome showing your prediction wrong (either direction).
- Condemning cell: outcome making the candidate insufficient regardless of headline score.

Write sorting rules for judgment words before unblinding. Treat "possible defect" (unclear/ambiguous/potential defect) as caught on a plant and as a fix-or-confirm work item on the candidate.

## Failure Modes

- Leak by evidence: clean task text, tell hidden in corpus or CLAUDE.md (discipline 1).
- Curating toward the answer: three broken runs in a row means vacate the seat (disciplines 4, 7).
- Reading the wanted outcome: score pre-committed cells, not the story.
- Trusting the player: confidence is not verification (discipline 8).
