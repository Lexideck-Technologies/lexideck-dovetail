# The four registries: what exists, what does not, and what to do about it

## Contents

- [A working set exists, and it is preserved here](#a-working-set-exists-and-it-is-preserved-here)
- [This is a record, not a roster](#this-is-a-record-not-a-roster) (what to do when you compose)
- [A related file that is not this](#a-related-file-that-is-not-this)

No authoritative enumeration of the four registries exists; the table below is the only working set, mirrored from `records/judge_panel.ts` (blob `faf4f19ea1deafdf12db778a4389d99878da0540`). The plane names are a prefix convention that nothing validates. Why: `thesis-and-provenance.md` § The four registries.

## A working set exists, and it is preserved here

Fourteen distinct qualified parameters, as `ROLE_DEFINITIONS` held them:

| Role | Qualified parameters | Drawback classes mapped to them |
|---|---|---|
| **J1 Grounding** | `logical.evidence_quality/cited`, `logical.falsification/cited` | `unsupported_citation`, `overclaimed_evidence` → evidence_quality; `contradicted_by_cited_bytes` → falsification |
| **J2 Coherence** | `logical.consistency/internal`, `logical.consistency/history`, `logical.constraint_satisfaction/kind` | `self_contradictory`, `history_inconsistent`, `kind_incoherent` respectively |
| **J3 Corroboration** | `logical.induction/world`, `logical.falsification/independent`, `logical.source_dependence/independent`, `sensorial.observation_quality/independent` | `uncorroborated` → induction/world; `authority_contradicted` → falsification/independent; `corroboration_ambiguous` → observation_quality/independent |
| **J4 Audit** (J5 Audit in `SKILL.md`) | `logical.hidden_assumptions/audit`, `logical.goodharting/audit`, `logical.coverage/audit`, `logical.abduction/audit`, `logical.counterfactuals/audit` | `rubric_gamed` → goodharting; `convention_blind` → coverage; `systematic_drift` → abduction |

Two observations worth carrying:

- **Thirteen of the fourteen are `logical`.** One is `sensorial`. `emotional` and
  `ethical` appear in no selection at all. That is the prefix-convention finding
  visible from the other side: three of the four planes did no work in the only
  implementation that existed.
- **J3's input list deliberately omits `citedBytes`** and the audit seat's (J5 here) omits
  `beliefOpinion`/`compositionState`. The blindness structure is enforced in the
  input allowlists, not in the parameter names.

## This is a record, not a roster

**Read this file as evidence about vocabulary, never as a cast to select from.**

The skill's own rule is that there is no default cast, and that a stored
composition is a record rather than a roster a later ceremony picks from. This
file is a stored composition. Shipping it would defeat the skill's central claim
if it were read as "the judges," so it is not that: it is one worked
instantiation, in one domain, whose registries did no computational work.

**What to do when you compose:**

1. Compose seats from the five invariant seats in `SKILL.md` and the context in front of you.
2. Where a parameter from the table above genuinely fits your driving question,
   **reuse the exact string** — the disjointness gate compares strings, so a
   private synonym silently defeats it.
3. Where none fits, coin one in the `registry.parameter/aspect` form and state
   that you coined it. Do not stretch an existing name to cover something it was
   not written for.
4. **Do not treat the four plane names as gates.** The audit's finding stands
   (`thesis-and-provenance.md` § The four registries):
   nothing ever validated them. Any claim that a gate rests on a registry is a
   claim this repository cannot support.

## A related file that is *not* this

The `better-skill-creator` skill ships `references/judge-registries.md`, which is
a fuller enumeration in the same `registry.parameter/aspect` grammar. **It is not
this registry and does not close this gap.** That file says so itself: its tables
are "this bundle's own vocabulary for one domain — grading statements about a
run's outputs — not a copy of the upstream registries, and they are deliberately
narrower." It credits this skill as the origin of the four-registry structure and
states that nothing in it depends on this skill being installed.

Borrow its *grammar* freely. Do not import its *names* into a composition here and
call them upstream, which would manufacture the enumeration this file states
never existed.
