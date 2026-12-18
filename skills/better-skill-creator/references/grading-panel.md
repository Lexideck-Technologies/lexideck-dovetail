# Grading with a composed panel

The default path for a graded run. One judge per expectation is cheaper and documented in
`agents/grader.md`; use the panel when the number is going to be believed.

## Contents

- [The three seats](#the-three-seats)
- [What it costs](#what-it-costs)
- [Running order](#running-order)
- [Reading what comes back](#reading-what-comes-back)
- [What it is known not to do](#what-it-is-known-not-to-do)
- [Spawn contracts](#spawn-contracts)

---

## The three seats

One verdict cannot carry both "does this statement hold?" and "is this statement worth applying?", so
three seats each answer one question, differently blind:

| seat | its question |
|---|---|
| grounding | does the artifact, opened at the place the statement addresses, exhibit what it says? |
| coherence | does satisfying this statement, as written, entail that the asked-for work was done? |
| corroboration | is there warrant from a channel that is not the artifact's own account of itself? |

**Compose the judges per skill, never reuse them.** Each invocation grades a different domain, so a
fixed panel would be miscalibrated for most of them. A stored composition is a record of one run,
never a roster the next run selects from.

## What it costs

Six sub-agents per graded run — characterizer, composer, three seats, audit — plus two scripts. Against
one for the single-judge path.

For a three-eval iteration that is roughly 18 spawns instead of 3. Say that out loud before spending
it. Use the panel when the answer will be acted on: deciding whether a rewrite helped, comparing two
versions, anything you would quote to someone else. Use the single grader when you are
sanity-checking your own draft and already know what you are looking for.

## Running order

This is the one running order for the panel; `agents/panel/seat-frame.md` points here.

1. **Characterize.** Spawn `agents/panel/characterizer.md` over the skill and the whole eval set. It
   sees every authored assertion with nothing marked. Writes `characterization.json`.
2. **Compose.** Spawn `agents/panel/composer.md` with `characterization_path`, `composition_path`,
   and `registries_path` (the absolute path to `references/judge-registries.md`). Never give it the
   statements. Writes `composition.json`: three seats, ten anchors each.
3. **Gate, before spending anything on seats.** Zero-model:

   ```bash
   python -m scripts.gate_panel <composition> --characterization <characterization> --json > <gate_report.json>
   ```

   Always pass `--characterization`; without it coverage is checked against the composition's own
   copy of the facets, which a composer can satisfy by deleting the uncovered ones. On a typed
   refusal, send the composer back with the report. After the second refusal, stop and report rather
   than judge through a defective cover.
4. **Pre-register** your expected verdicts to a timestamped file that no characterizer, composer or
   seat can read; hand it only to the audit, as `prereg_path`. A pre-registration whose bytes reach a prompt is a work order, not a forecast.
5. **Write the material manifest and render.** Zero-model, never by hand:

   ```bash
   python -m scripts.render_seats <composition> --evals <evals.json> --emit-manifest-template <material.json>
   python -m scripts.render_seats <composition> --evals <evals.json> --material <material.json> --out <dir>
   ```

   Fill the template by the rule in `agents/panel/seat-frame.md` § *Filling rules*; its schema is
   `references/schemas.md` §13. The render writes `seat_<seat>.md` per seat and `render_manifest.json`.
   On a typed refusal it writes nothing: fix the manifest and re-run.
6. **Spawn the three seats in parallel**, each in its own clean context, each from its rendered file
   and nothing else. Record per seat at spawn time: `subagent_tokens`, `tool_uses`, `duration_ms`, and
   the transcript path.
7. **Compose the returns** by the gates in `agents/panel/seat-frame.md`. Write `grading.json` and the
   disposition (`references/schemas.md` §13).
8. **Audit.** Spawn `agents/panel/audit.md` with the inputs in its spawn contract below. It renders
   findings and never gates. Write its `### Expectation-set findings` into `grading.json`'s
   `eval_feedback`.

## Reading what comes back

**A `fail` from any seat decides the item.** A `pass` elsewhere is another seat reporting its own
question satisfied, not a rebuttal.

**Two or more abstentions decide it too, as `abstain`.** A lone `pass` over two abstentions is one
seat's narrow question promoted to a claim about the item.

**Every seat abstention reaches the record**, in `seatAbstentions`, whether or not it survives into
the item verdict. `summary.abstained` counts expectations; `summary.seat_abstained` counts seat
returns. Anything that makes those two agree has lost the signal.

**`panel`, `summary.seat_abstained` and `summary.vacuous_passes` stay in `grading.json`.** The
aggregator projects a fixed key set and does not carry them into `benchmark.json`; per-item
`seatAbstentions` and `vacuous` do arrive there, inside `runs[].expectations`. Read the three counts
from each `grading.json`.

**`vacuous: true` beside a `pass`** means the statement is true and satisfying it proved nothing — a
universal over an empty file. The pass stays a pass; the flag and the count are what discount it.

**Abstention reasons name who fixes it**: `evidence` → supply the artifact; `jurisdiction` → reassign
the judge; `underspecified` → **rewrite the assertion**.

## What it is known not to do

- **It does not decide statements nobody could decide.** If no seat's channels reach the truthmaker —
  a claim about how the run executed, with no transcript — the panel abstains, and that abstention was
  guaranteed by the composition rather than earned by looking. Read it as *untestable as composed*,
  not as evidence about the artifact.
- **It does not fix your assertions.** Statements routinely miss the thing the requester actually
  feared; seats report that under `eval_feedback`, and nothing counts it for you.
- **Abstention typing is where careful readers disagree.** Treat an abstention's reason as less
  certain than a pass or fail. The typing procedure narrows the disagreement; it does not eliminate
  it.
- **An `evidence` abstention is relative to the tools in hand.** If a seat abstains on evidence, ask
  whether a tool it lacked would have reached the material; the characterizer and the single-judge
  grader take `inspection_tools`, a rendered seat does not.

## Spawn contracts

A sub-agent lands cold. A parameter you do not pass is read as *"that file does not exist for this
run"*, not as *"go and find it"*.

| Spawning | Required | Optional |
|---|---|---|
| panel characterizer | `skill_dir`, `evals_path`, `characterization_path` | `outputs_sample`, `inspection_tools` |
| panel composer | `characterization_path`, `registries_path`, `composition_path` | — |
| panel seat | rendered by `scripts.render_seats` — do not hand-build | — |
| panel audit | `composition_path`, `characterization_path`, `seat_prompts`, `seat_returns`, `telemetry`, `render_manifest_path`, `disposition` | `transcript_paths`, `gate_report`, `prereg_path` |
| grader (single-judge) | `expectations`, `eval_prompt`, `outputs_dir`, `grading_path` | `transcript_path`, `user_notes_path`, `inspection_tools` |
| analyzer | `benchmark_path`, `notes_path` | `skill_path` |
| comparator | run the `<blinding_protocol>` first; pass only what it produces | — |

`eval_prompt` is the one people skip. Without it a judge cannot separate genuine completion from
output that merely has the right shape.

Without `disposition` the audit cannot check whether every seat abstention reached the record; without
`render_manifest_path` it can judge seat separation only from the seats' own reports.
