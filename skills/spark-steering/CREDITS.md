# Credits

Credits for the Lexideck Dovetail fork of this skill.

## The paper

The five SPARK axes (Skills, Personalities, Approaches, Resources, Knowledge), and the rule that goals sit outside SPARK, come from:

David Pearl, Matthew Murphy and James Intriligator, [Polymorphic Combinatorial Frameworks (PCF): Guiding the Design of Mathematically-Grounded, Adaptive AI Agents](https://arxiv.org/abs/2508.01581), arXiv:2508.01581 (2025).

## Original skill

**SPARK Steering** by OpenCnid Labs (Cnid), licensed under Creative Commons Attribution 4.0 International (CC BY 4.0): https://creativecommons.org/licenses/by/4.0/. Original repository: https://github.com/cnidrs/spark-steering, carried into Dovetail at commit `d00a82ce8687e884ab99d15782a9670914463144` ([docs/provenance.md](../../docs/provenance.md)).

## The reference data

`references/steer-1-levers.md` and `references/steer-3-costs.md` are built from a map of one Claude Code build (CLI 2.1.215): 373 primitives in 7 wave files. Every claim in the notes cites a primitive by its exact heading.

Moved out of the instruction files on 18 December 2026, quoted as they stood at `fa05c80`.

From `SKILL.md`, the measurement behind "Weight against R":

> It holds 40.1% of the mapped capability mass and is dominant in 233 of 373 primitives, which makes it the cheapest and most reachable class of move — and therefore the default guess even when the gap sits elsewhere.

From `references/steer-1-levers.md`, how the lever tables were built:

> Derived from `ALL-PRIMITIVES.json` (373 primitives, 7 wave files) against
> `PRIMITIVE-SCHEMA.md`. For each axis: the self-observable signature of a
> deficit on that axis, then the highest-leverage-per-cost primitives that move
> it. Capped at 5 levers/axis, 25 rows total. Every lever cites a corpus
> primitive by its exact `### ` heading.

From `references/steer-1-levers.md`, after the un-tool row:

> Not in the original
> 373-primitive survey; its lineage is in `CREDITS.md`.

## The un-tool

Added to `references/steer-1-levers.md` on 2026-07-19 by Matthew Murphy; not in
the original 373-primitive survey. The survey's five P levers all move toward
less interruption, and it concluded that no lever existed for the opposite
direction. That conclusion was an artifact of the method: every primitive was
found by enumerating things with a surface (a tool schema, a config file, a
flag), and asking the user in the chat channel has no schema. The survey's only
primitive aimed at asking, `Env_Var_Enable_Ask_User_Question_Tool`, was
observed by name only, its effect inferred rather than exercised.

In PCF's construction the base category `I` is user instructions and task
contexts, and every axis is tied to it by an anchoring functor
`p_X : C_X → I` [§2.4.2]; a covering family `{U_i → U}` is a localized
refinement [§2.4.1]. Asking the user takes an underdetermined instruction `U`
and returns a family of clarified sub-instructions that jointly determine it: a
Grothendieck cover in the base category. The sheaf condition then requires those
clarifications to agree on overlaps, which is the constraint that a user's
answers must be mutually consistent to be usable. A cover in `I` is not an
object in any `C_X`, which is why axis enumeration could not find it. The
decision to ask is P; the effect lands in `I`.

The base category, anchoring functors and covering families are the paper's
[§2.4.1 to 2.4.2]. Reading "ask the user" as a cover in `I` is this skill's
extension, not the paper's claim, recorded as an extension so it can be rejected
without touching anything the paper says.

## Changes in Lexideck Dovetail

- 7 December 2026: this file, and a pointer to it at the end of `SKILL.md`. Requested by Matthew Murphy, written with Claude (Opus 5.5).
- 7 December 2026: `references/steer-3-costs.md` names its source file without the local folder it was kept in.
- 18 December 2026: the un-tool's derivation and provenance moved from `references/steer-1-levers.md` to this file; the lever row stays there. The confusable pairs now live only in `SKILL.md`, and the P vs A pair says when to ask in chat. The Uncovered bullet saying no lever exists for asking more was removed; its one data point is kept above. Both references gained a contents list. The description now addresses the user, since the skill is started by name only.
- 18 December 2026: the measurement behind "Weight against R" in `SKILL.md`, and the corpus derivation and survey note in `references/steer-1-levers.md`, moved to this file; the rules stay in the skill.
