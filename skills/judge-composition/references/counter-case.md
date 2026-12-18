# Counter-case and the rests_on field

## Contents

- [Counter-case (J2)](#counter-case-j2)
- [The rests_on field](#the-rests_on-field)
- [J5 on rests_on](#j5-on-rests_on)

## Counter-case (J2)

A counter-case tests whether named premises force a conclusion. It keeps every premise true and changes only what the premises leave open, so it never disputes a premise (that stays outside J2) and it ends inside the frame.

1. **Name the step.** Quote, with addresses, the conclusion and the spans it is drawn from. Target steps that assert what must hold: an exclusion, an "only", a necessity, a universal, a cause stated as following. A step whose premise is unnamed is already a J2 drawback (SKILL.md § J2 Coherence); the counter-case runs on steps that name theirs.
2. **Build one case.** List what the conclusion asserts about: the entities, values or times it names or excludes. For each entry the cited spans, the frame's definitions and the live record leave unfixed, set it to the value the conclusion excludes, if the frame permits that value. Keep every cited span true and every definition holding. The case is built when the conclusion fails under it.
3. **Record a built case** as a drawback of the class for a step that does not follow. Its evidence is the quoted spans it keeps true, which are source bytes under the evidence-first standard, followed by the case. Write it ``quote "<span>" at <address>; case `<fills>` -> `<the conclusion, now false>` ``. A case too long for one line goes in a file in the run folder, and the case segment names that file: ``quote "<span>" at <address>; case `<file>` -> `<the conclusion, now false>` ``. Set `potential` to the strongest conclusion the premises do force.
   If a fill is ruled out only by a span the step does not cite, record the drawback for a premise that goes unnamed, with `potential` naming that span.
4. **Stop.** A built case settles the step. If the list has no unfixed entry, or no permitted value makes the conclusion fail, the step is clean. Do not extend the frame, add entities nothing cited names, or try a second value for one entry.

- **Not a counter-case:** a case in which the conclusion still holds; a fill the frame or the live record rules out; a cited span supposed false, a source supposed faulty or forged, or a factor nothing cited points to. None yields a drawback, and a doubt of this kind does not change the verdict.
- **Another seat's question:** a byte the seat can quote showing a cited span false (J1, J3), and whether a step stated as likely or as the best reading is in fact likely (empirical weighing). One permissible case does not refute a likelihood. If such a question is the seat's only concern, the item is abstain (jurisdiction).
- **Boundary with J1 and J3:** J1 asks whether the cited bytes say the opposite; J3 asks whether evidence outside the citation chain goes against the claim. A counter-case keeps every cited byte true and adds no evidence, so it is J2's alone.
- **Shapes:**
  - `"only {A} can {Act}"`, where the cited record constrains {A} and leaves {B} open. Case: a value for {B}, permitted by the frame, under which {B} can {Act}. `potential`: "{A} can {Act}; the record does not exclude {B}".
  - `"{P} and {Q} at the same {T} exclude {Independent} readings"`, where the frame's definition of {Independent} says nothing about timing. Case: two {Independent} sources, each recording at {T}. `potential`: "{P} and {Q} coincide at {T}; the record leaves their dependence open".

## The rests_on field

Every verdict seat writes `rests_on` in its Step 5 output.

- **What it holds.** The one premise the verdict falls without, for `clean` and `drawback`. `null` for `abstain`. A clean given by a seat's invariant default (J4: When unsure, clean) writes `default`.
- **Form.** The premise as one sentence in the seat's words, then `<-` and the span or command it is read from: `<premise> <- quote "<span>" at <address>` or ``<premise> <- command `<cmd>` -> `<output>` ``. When the premise is a span word for word, give the quote alone. Where two premises are needed jointly, give each with its own source, separated by `;`. The premise sentence carries no quotation marks, because the filter reads sources after `<-`.
- **What the filter checks** (`scripts/verdict_filter.py`). Only that the source is where it says, by the same address rules as `evidence`; the premise sentence is not checked.
  - On a `drawback`: a field that names no source, or a source that is unpaid, unfound or misplaced (or unlocated under `--strict-address`), demotes the drawback, and its `filter_note` begins `rests_on: `.
  - On a `clean`: the verdict stands. A failing source adds a `filter_note` and counts toward `rests_on_failed`.
  - Missing or `null` on `clean` or `drawback`: a `filter_note` "no rests_on". Under `--require-rests-on`, such a drawback is demoted `unpaid`.
  - `default` on a `clean` is counted and not checked. On a `drawback` it names no source, and the drawback is demoted `unpaid`.

## J5 on rests_on

Verdict-facing blindness keeps J2 from seeing other seats' output, so J5 runs the counter-case method on each verdict seat's `rests_on`. J5 still renders findings only.

- Keep the seat's cited spans true and the frame's definitions holding, fill only what they leave open, and make the premise fail.
- A built case is an `unforced_reason` finding: a verdict resting on a premise its cited source does not force. The case is its evidence.
- State whether the verdict stands on another premise in the record (right verdict, wrong reason) or loses its support.
- Start with the items the filter noted for `rests_on`. A `default` is not tested.
