---
name: spark-steering
description: Type /lexideck-dovetail:spark-steering (Claude Code plugin), /spark-steering (copy install) or $spark-steering (Codex) when the agent is stuck mid-task, when its output is shallow despite a clean tool run, or before you add a permission rule, MCP server, plugin, subagent, CLAUDE.md, memory file, or new skill. It diagnoses which SPARK axis (Skills, Personalities, Approaches, Resources, Knowledge) is actually short before any fix, and moves only that one. Also for steering, adapting, tuning, or reconfiguring an agent's SPARK coordinates. Started by name only.
disable-model-invocation: true
---

# SPARK Steering

Diagnose before configuring. Fixing without locating the short axis adds permanent capability for a temporary gap, paying rent every future turn.

## The question is location, not fitness

Ask which axis is short, not "will this help finish the task" (scoring against the goal misfires identically every time).

- S (Skills): right tool ran cleanly, yet output is shallow or wrong and rerunning will not fix it.
- P (Personalities): friction is over who decides and when they are told; more access or facts would not change it.
- A (Approaches): work is identical inline, delegated, or parallel; only ownership or ordering is wrong.
- R (Resources): call fails on permission/denial, out-of-scope path, `InputValidationError`, or missing connector.
- K (Knowledge): re-deriving the same fact, asking the user to repeat stated context, guessing conventions instead of citing them.

## Ask first (the un-tool)

The cheapest lever is not a tool call: asking the user in chat is a P-axis move with zero schema, install, or recurring cost. If the gap is "this should have asked and didn't," use it before installing permanent configuration. Lever row: `references/steer-1-levers.md`, P block.

## Rule out the adjacent axis first

Pass the relevant gate before committing:

- S vs R: "I can't do this" after the tool ran is S (weak result), not R (missing resource). Check the roster before adding connectors.
- R vs K: empty query may be retrieval phrasing (K), not missing resource (R). Reissue with different terms first.
- P vs A: a pause-to-ask issue is P (values or scope only the user decides), not A (ordering independent steps). Ask in chat now if answerable in this task; use `Spawn_Background_Suggestion_Task` only for outside issues.
- A vs R: slow multi-subagent runs may be decomposition (A), not budget (R). If identical work fits fewer calls with no new tool/permission, it is A.

Weight against R: it is the most reachable move and the default wrong guess. Rule out S, P, A, and K first.

## Pull the lever, don't recall it

Read the `## Contents` block of each reference first, then only the block needed (never load references whole):

```
Grep "^## {AXIS_LETTER} — " references/steer-1-levers.md -A 20
```

For recurring cost and oversubscription signs:

```
Grep "{Cost_Class_Heading_Or_Symptom_Keyword_From_steer-3_Contents}" references/steer-3-costs.md -A 6
```

## Self-check before you move

Fill from actual session state, not hypotheticals. Act on the lever line only.

```
Symptom: {Concrete_Observable_Behavior_Just_Happened_Not_A_Feeling}
Axis: {S|P|A|R|K}
Confusable ruled out: {Adjacent_Axis} - {One_Clause_Discriminating_Test_And_Its_Result}
Cheaper move considered: {Asking_The_User|Named_Cheaper_Lever} - {Why_It_Does_Not_Suffice}
Lever: {Exact_Primitive_Name_From_Reference} - {What_It_Concretely_Changes}
Spends: {Cost_Class_Heading_From_steer-3}, paid {Once_At_Install|Every_Turn|Every_Matching_Call}
Left unmoved: {Other_Axis_That_Looked_Tempting} - {Why_Moving_It_Would_Not_Fix_This_Symptom}
```

The last two lines are required: naming an unmoved axis and a rejected cheaper move separates steering from reflexive accumulation.

---

What a flag or setting actually does once flipped is outside this skill's scope; verify any fix mechanism against the harness before installing.

SPARK axes come from [Polymorphic Combinatorial Frameworks (PCF)](https://arxiv.org/abs/2508.01581) (arXiv:2508.01581). Credits: CREDITS.md.
