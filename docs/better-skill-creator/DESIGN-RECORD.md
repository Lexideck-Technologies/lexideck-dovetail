# better-skill-creator design record

Passages moved out of the skill's instruction files on 18 December 2026, quoted as they stood at
fa05c80. Each keeps the history, measurement or design reason it carried. The rules they supported
are now stated without them in the files named.

## Contents

1. [Grading verdicts: the retired fail rule](#grading-verdicts-the-retired-fail-rule)
2. [Fields and columns that were removed](#fields-and-columns-that-were-removed)
3. [Typing an abstention: worked cases and the origin of the third reason](#typing-an-abstention-worked-cases-and-the-origin-of-the-third-reason)
4. [Panel rendering: the hand-rendered runs](#panel-rendering-the-hand-rendered-runs)
5. [Panel composition: measured cases behind the gates](#panel-composition-measured-cases-behind-the-gates)
6. [Open request: carry three panel fields through the aggregator](#open-request-carry-three-panel-fields-through-the-aggregator)
7. [Lineage](#lineage)
8. [Description optimization: probe isolation, cost and permission modes](#description-optimization-probe-isolation-cost-and-permission-modes)
9. [Packaging and distribution](#packaging-and-distribution)
10. [Workspace and aggregation history](#workspace-and-aggregation-history)
11. [Plugin skill copies](#plugin-skill-copies)

## Grading verdicts: the retired fail rule

From `agents/grader.md`, lines 104 to 113. Why `abstain` replaced the rule that an undecidable expectation fails.

> ### Abstention is a verdict, not a hedge
>
> An earlier version of this file said: *"when you genuinely cannot tell, it fails."* That rule is
> **retired**. It made one byte carry two different findings — "the evidence shows this is false" and "no
> evidence could settle this" — and nothing downstream could separate them. An expectation nobody could
> check counted as evidence against the skill, so a skill scored badly for a property of its *eval set*
> and the number carried no trace of why.
>
> `abstain` is now the honest answer to "I cannot tell", and it does not drag the rate down: abstentions
> leave the pass-rate denominator entirely. That is the point. It is also the risk.

From `agents/grader.md`, lines 45 to 48. Why there is no `passed` boolean.

> 2. **`verdict` is one of three JSON strings** — `"pass"`, `"fail"`, `"abstain"`. Not a boolean, not a
>    boolean spelled as a string, not `"true"`, not `1`. There is **no** `passed` field: it was removed,
>    not kept alongside `verdict`, because two representations of one fact that must agree drift the
>    first time either is edited.

From `references/schemas.md`, lines 393 to 425. Why abstentions leave the pass-rate denominator.

> ### Why abstention leaves the denominator
>
> `pass_rate` answers one question: *of the expectations this judge actually ruled on, what fraction did
> the run satisfy?* An abstention is the judge declining to rule. Putting it in the denominator answers a
> different question — *of everything anyone asked about, what fraction was demonstrated?* — and then
> prints the answer under the first question's name.
>
> The two diverge in the direction that matters. Under the previous contract there was no third state and
> `agents/grader.md` resolved the gap explicitly: *"when you genuinely cannot tell, it fails."* So an
> expectation the judge had no way to check counted as evidence **against** the skill. A skill whose evals
> asked about things the outputs could not show scored badly for a property of the eval set, and the
> number carried no trace of it. That is this codebase's own defect class — a confident number over data
> that does not support it — sitting inside the instrument that produces the numbers.
>
> Keeping abstentions in the denominator has a second cost: it makes the rate move for reasons that have
> nothing to do with the skill. Add a transcript-only assertion and the rate drops; supply a transcript
> next iteration and it rises. Nothing about the skill changed either time.
>
> So the rate is computed over the ruled-on set, and the abstentions are reported **beside** it rather
> than folded into it. This is the same rule as the `—` for a missing `timing.json`, applied one level
> in: absent data stays absent instead of being substituted with a number that renders as a legitimate
> measurement.
>
> The denominator can go to zero, and that is why `pass_rate` is nullable. A run whose expectations all
> abstained has **no** pass rate. It is not 0%, it is not 100%, and it contributes nothing to a mean or a
> delta — `aggregate_benchmark` drops it exactly as it drops a missing duration. Writing `0.0` there is
> the failure this whole rewrite exists to close, and the validator rejects it by name.
>
> The trade runs both ways and neither end is safe. A judge that abstains freely produces a benchmark
> measuring nothing while looking rigorous — a 100% pass rate over two graded checks and nine abstentions
> is a much weaker result than 100% over eleven, and `pass_rate` alone renders them identically. That is
> why the abstention count travels with every rate: into `benchmark.json`, into `benchmark.md`, and onto
> the viewer, so the reader who sees the rate also sees what it was computed over.

From `references/schemas.md`, lines 442 to 446. Why the migration cannot be mechanical.

> The three abstention rows are the whole point of the change, and they are the ones a mechanical
> migration cannot do for you: the previous contract wrote the same byte for all four of "verified
> false", "could not tell", "not my call", and "nobody could tell", so the distinction has to be
> recovered from the evidence text or the run re-graded. A migration that maps every `false` to
> `"fail"` preserves the defect.

## Fields and columns that were removed

From `agents/grader.md`, lines 78 to 92. The `timing` and `execution_metrics` blocks.

> 6. **Write no `timing` block.** Wall-clock time and token counts live in `timing.json`, written by the
>    orchestrator at the only moment that data exists. Timing is not your measurement to make: your own
>    thinking time is not the skill's, and you have no token count to report. The validator names a
>    `timing` block here in a warning and the aggregator ignores it, so writing one costs you the
>    warning and buys nothing; under older readers it took precedence over `timing.json` and closed the
>    only path a token count could travel, and every configuration then reported `0` tokens.
>
> 7. **Write no `execution_metrics` block.** It was defined as a copy of an executor's `metrics.json`,
>    and nothing in this workflow produces that file. Every column it once fed — an output-volume count,
>    a tool-call count, an error count — has since been **removed** from `benchmark.json` and from the
>    viewer rather than left permanently empty, because a column that is blank on every run forever
>    reads as "measured, and the answer was nothing." Nothing reads this block today, so writing one
>    publishes nothing: it only re-supplies the input that would argue for bringing those columns back.
>    Counts you assembled by reading a transcript are not measurements, and they are the reason the
>    columns went.

From `agents/analyzer.md`, lines 32 to 40. Why `benchmark.json` has no output-volume, tool-call or error columns.

> 2. **`runs[].result` carries exactly seven keys — `pass_rate`, `passed`, `failed`, `abstained`,
>    `total`, `time_seconds`, `tokens`.** There is no output-volume column, no tool-call count, and no
>    error count anywhere in `benchmark.json`. Their only source was an `execution_metrics` block fed by
>    a `metrics.json` that no step in this workflow has ever written, so they were **removed rather than
>    nulled**: a field that is permanently `null` reads as "measured, and the answer was nothing,"
>    which is the same class of falsehood as a `0`. `null` is for data that could have been there this
>    run and was not; absence is for data that can never be there. Their absence is pinned by
>    `tests/test_benchmark_contracts.py`. Read the seven keys above; there is no eighth, and a note
>    reporting one as unmeasured is a finding about a measurement that does not exist.

From `references/schemas.md`, lines 191 to 201. `metrics.json` and `execution_metrics`.

> There is **no `metrics.json`**. Earlier versions of this document specified one, described as the
> output of an executor agent; no such agent exists, nothing ever wrote the file, and the grader block
> that consumed it (`execution_metrics`) was retired because its `output_chars` was being published
> under the heading "Tokens". Token counts come from `timing.json` and from nowhere else.
>
> `execution_metrics` is now read by nothing, anywhere in the bundle. That is pinned by a test in the
> aggregator's suite: a fixture carrying a full `execution_metrics` block asserts the block stays
> inert. So if you open an old workspace and find one, it is **ignored, not misparsed** — no column
> downstream is derived from it, and deleting it changes no number. The same goes for the
> `tool_calls`, `errors` and `output_chars` fields it used to feed, which no longer appear in
> `benchmark.json` at all ([§7](../../skills/better-skill-creator/references/schemas.md#7-benchmarkjson-and-benchmarkmd)).

From `references/schemas.md`, lines 223 to 226. Why the `timing.json` example values are fake.

> The three values are deliberately round and deliberately fake — they are here to show the types, not a
> measurement. Write what the notification actually reported. A number copied out of this document is
> indistinguishable downstream from one you observed, which is the whole reason the token column was
> wrong for so long.

From `references/schemas.md`, lines 235 to 236. Retired `timing.json` keys.

> No other keys. Earlier versions listed `executor_start`, `executor_end`, `grader_start`, `grader_end`,
> `executor_duration_seconds` and `grader_duration_seconds`; nothing has ever read them.

From `references/schemas.md`, lines 517 to 524. Why `timing` and `execution_metrics` must not appear in `grading.json`.

> - **`timing`.** Timing lives only in `timing.json`. A `timing` block here used to take precedence over
>   that file and close the only path the token count could travel, so the benchmark reported the wrong
>   number for every configuration.
> - **`execution_metrics`.** Its `output_chars` is a character count, and it reached the benchmark under
>   the heading "Tokens". Characters run roughly 4× tokens, so the number always looked plausible.
>
> Both are warnings rather than errors today — they are ignored rather than obeyed, and a test pins
> `execution_metrics` as inert — but a grader that writes either is not following `agents/grader.md`.

From `references/schemas.md`, lines 718 to 723. Removed `runs[].result` fields.

>     `output_chars`, `tool_calls` and `errors` used to sit here and are now **gone**, not nulled.
>     Their only source was the `execution_metrics` block, which was fed by `metrics.json`, which never
>     had a producer ([§4](../../skills/better-skill-creator/references/schemas.md#4-run-outputs)). With the producer gone they were unmeasurable in every
>     workspace, forever — and a field that is permanently `null` reads as a measurement that came back
>     empty, which is the same class of lie as a `0`. `null` is for data that could have been there
>     this time and was not; absence is for data that can never be there. Do not add them back by hand.

## Typing an abstention: worked cases and the origin of the third reason

From `references/schemas.md`, lines 334 to 391. The full procedure as schemas.md stated it, with two worked cases. The procedure now lives in agents/grader.md and agents/panel/seat-frame.md.

> ### Typing an abstention
>
> The three reasons are only worth having if two judges sort the same abstention into the same one.
> Definitions alone do not achieve that — *"outside what this judge can rule on"* and *"no judge could
> rule"* are both true of a great many statements, and a judge picking the closest-sounding description
> picks by temperament. So the reason is chosen by a procedure, stated in the same words in
> `agents/grader.md` and in `agents/panel/seat-frame.md`'s invariant output block:
>
> **Three questions, in order. The first the judge can answer *yes* to decides.**
>
> | # | Question | Reason | Repair, and whose |
> |---|---|---|---|
> | 1 | Is something missing that **this run** could have produced — a transcript, an input, a rendered view — that would let you rule under a standard you already hold? | `evidence` | supply the missing artifact — the harness's |
> | 2 | Does a standard that decides it **already exist outside you** — one whose holder you could name, and that two of its holders would apply alike? | `jurisdiction` | reassign the judge — the panel's |
> | 3 | Can you **quote the open term** — the word nobody defined, the comparison with no baseline, the threshold nobody set — and say what fixing it would look like? | `underspecified` | rewrite the assertion — the eval author's |
>
> **None of the three answerable is `jurisdiction`.** Failing to find a standard is not the same as
> establishing that none exists, and the second is much the stronger claim. That is also why question 3
> is affirmative rather than a fall-through: it makes `underspecified` — the only reason that locates
> the defect outside both the judge and the run, and therefore the cheapest one to write — the answer
> that has to be earned, and leaves the humble answer as the residue.
>
> Two clauses stop the questions collapsing into each other:
>
> - **A standard handed in from outside is not evidence.** A specification, a regulation, a rubric, or
>   a definition of the disputed word does not fill a gap in the material; it confers standing the
>   judge did not have. Question 1 covers artifacts of *this run* only. Without this clause every
>   standard-shaped gap can be re-described as a missing document and question 1 swallows the other two.
> - **A preference nobody has fixed is not a standard.** Question 2 asks whether the standard already
>   exists, not whether someone could produce one on request. If the route to a ruling runs through
>   somebody *writing down* a threshold that does not exist yet, that is question 3. Without this
>   clause, "the requester knows what they meant" turns every underspecified assertion into a
>   jurisdiction abstention and the third reason never fires.
>
> **Worked against the two cases nearest the line.** These are here and not in any prompt: a judge that
> reads a worked case reads it as a pattern to match, and the procedure has to survive on statements
> nobody anticipated.
>
> - *A privacy notice, against "satisfies the disclosure requirements."* Q1: nothing is missing — the
>   notice is complete and in hand. Q2: a standard exists, written down in law and applied alike by the
>   people who hold it, and this judge is not one of them → **`jurisdiction`**. The repair is routing:
>   give it to a judge with that standing, or confer the standing by supplying the standard. Note that
>   supplying the regulation is *not* the `evidence` repair, and the first clause above is what keeps it
>   from being mistaken for one.
> - *A rewrite, against "less corporate."* Q1: nothing is missing. Q2: the requester named a direction,
>   not a threshold; two readers of "less corporate" would not converge, and nobody holds a standard
>   that decides it — it would have to be written first. Q3: the open term is quotable —"less
>   corporate", with no baseline text and no scale → **`underspecified`**. The repair is the author's.
>
> The two differ on question 2 and nothing else, which is the boundary the field exists to carry: a
> standard that exists and belongs to someone, versus no standard for anyone to hold.
>
> **Where the procedure leaves a real disagreement**, it leaves it in a legible place. The item that
> established the third reason — a comparative claim carrying an undefined term, on which two
> independent blind readers split, one ruling it decidable and the other saying no judge could reach it
> — is a disagreement about question 2: whether the domain has a convention that somebody holds. That
> is a question people can argue about with evidence. Two judges disagreeing about which of three
> descriptions "feels closest" is not.

From `agents/panel/seat-frame.md`, lines 373 to 379. Where the third reason came from.

> - `seat` is a name from `panel.seats`. `abstainReason` is that seat's own typed reason, verbatim,
>   never the composed one — a seat that said `underspecified` on an item whose composed reason came out
>   `evidence` is exactly the disagreement worth keeping. That split is where the third reason came
>   from: two independent blind readers of one sixteen-item corpus disagreed on exactly one item, and it
>   was a comparative claim with an undefined term — one ruled it decidable, the other said no judge
>   could reach it. A record that keeps only the composed reason loses the one item that taught the
>   distinction.

## Panel rendering: the hand-rendered runs

From `agents/panel/seat-frame.md`, lines 167 to 175. Why seat prompts are rendered by script.

> **Render this with `scripts.render_seats`, never by hand.** Two runs were rendered by hand against the
> paragraph above and both handed a byte-identical `<evidence>` block to all three seats — every path to
> everyone, closed by a sentence saying each seat's allowlist governed which of them it could read. That
> converts the allowlist back into a promise, and it puts an instruction inside the one section
> `<identity>` tells the seat is never instruction. The breach was demonstrable: run 1's grounding
> `inputs` declared the producing agent's prose note *withheld from this seat by design*, the note files
> sat in the directories it was pointed at, and its return cited one of them. The orchestrator who did
> that was following this paragraph and got it wrong anyway — which is the argument that put the
> instantiation gates in `gate_panel.py` rather than in prose, and it applies here identically.

From `agents/panel/seat-frame.md`, lines 182 to 195. Why the material manifest exists and what the render report proves.

> `--material` is a manifest **you** write. It binds each seat's `inputs` entries — prose the composer
> wrote at runtime — to concrete paths, because nothing machine-readable in the composition does, and a
> mapping guessed at render time is the defect wearing a smaller hat. `--emit-manifest-template` writes
> the skeleton: every entry quoted verbatim so nobody re-types one, every binding empty so nobody renders
> against a guess. The renderer refuses — non-zero, having written nothing — on an entry bound to no
> channel, an entry whose quoted text has drifted from the composition's, two channels colliding on a
> path without declaring it, a channel that matches nothing anywhere, a seat admitting no path, or an
> admitted path carrying a configuration name. There is no fallback to handing every seat everything,
> because that fallback *is* the defect.
>
> It writes `render_manifest.json` beside the prompts, naming per seat every path admitted and every path
> withheld, and the SHA-256 of each of the four sections. That is what makes a seat's independence
> checkable from the record rather than from anyone's word: `<identity>` and `<output_schema>` carry one
> digest across every seat, and `<evidence>` carries a different one wherever the allowlists differ.

From `references/grading-panel.md`, lines 77 to 80. The audit that found the hand-rendered runs.

> Each seat gets only what its own `inputs` allowlist admits. This is the seats' separation made real:
> corroboration's independence is a fact about which bytes it was handed, not a promise it made. Two
> runs rendered by hand both gave every seat everything and asked each to police itself — an audit
> found it, and every conclusion downstream had to be qualified.

## Panel composition: measured cases behind the gates

From `agents/panel/seat-frame.md`, lines 42 to 48. Absorbed abstentions: eleven seat abstentions, one in the record.

> 6. **A seat return the composition absorbs still reaches the record.** The composed verdict summarizes
>    the seat returns; it does not replace them. On a measured run eleven seats abstained and the
>    composed verdicts carried one — the other ten left no trace, and nothing errored, because
>    absorption is not a malformed file. Abstention exists so a rate can be read against the
>    count of things nobody could rule on, and a record holding only the abstentions that happened to
>    survive composition reports that count as a ninth of itself, confidently. Every seat abstention goes
>    into `expectations[].seatAbstentions` whether or not it reached the item verdict.

From `agents/panel/seat-frame.md`, lines 203 to 221. Why the `vacuous` and `abstainReason` glosses stay in the frame.

> The glosses on `abstainReason` and on `vacuous` are part of the verbatim block and are not trimmed.
> They are the same bytes for every seat, every run and every skill, so they prime nothing, and each one
> is the only channel its finding has.
>
> Without the `vacuous` gloss the seat has no way to report *"this is true of the artifact, and
> satisfying it proves nothing."* A seat handed that finding and no channel for it does not drop it; it
> routes it through the nearest channel it has, which is `fail`, and returns a false `fail` on a
> literally true statement. That is measured, not hypothesized: a universal over an empty file, true on
> both blind readings, came back `fail`/`vacuous_membership` from the seat whose composed subject matter
> explicitly includes *universals an empty artifact satisfies*. The composer was right to give that seat
> the question. The frame was wrong to leave it one verdict short of being able to answer.
>
> The `abstainReason` gloss carries the bar for `underspecified`, and the bar is what the bytes are for.
> The reason itself has to exist — a statement no judge could rule on, filed as `evidence`, sends
> someone to capture a transcript that would not have helped, and filed as `jurisdiction` sends them to
> recompose a panel that was fine. But it is also the only one of the three that locates the defect
> outside the panel, which makes it the cheapest thing a tired seat can write. Naming the open term is
> the price, and it is stated in the same invariant bytes as the reason so that no seat receives one
> without the other.

From `agents/panel/composer.md`, lines 247 to 254. The vacuous failure class.

>     **No class may be triggered by a statement that is true.** A `fail` says the statement is false of
>     the material. Vacuity is not falsity — "true, and satisfying it proves nothing" is reported as
>     `vacuous: true` beside `pass`, which is a field in the seat's output schema and is the only
>     channel for it. A class named for that condition looks like the right home and is the trap: it
>     makes the seat return `fail` on a statement it has just verified. This is measured. A universal
>     over an empty file, true on two independent blind readings, came back `fail`/`vacuous_membership`
>     from a coherence seat that had reasoned correctly about the artifact and had nowhere else to put
>     the finding. The seat was not wrong; its taxonomy was one class too wide.

From `agents/panel/seat-frame.md`, lines 245 to 270. Why the composed reason order is evidence, underspecified, jurisdiction.

> **That order is not a separate rule to remember. It is the seats' own three questions, run once more
> over what the panel returned.** A seat answers *is something missing / does a standard exist elsewhere
> / can I quote the open term* about itself; the composition asks the same three about the panel, and
> takes the first that any seat answered *yes* to. One rule at both scales, which is why it does not
> drift.
>
> `evidence` outranks both because question 1 is answered by a seat *about itself*: it had standing, and
> it can name the artifact that would have settled the item. That claim also contradicts
> `underspecified` outright — a statement one seat says an artifact would settle is not one no judge with
> any evidence could rule on — so on that split the panel is not choosing a shade, it is choosing
> between two incompatible reports. It takes the checkable one. The repairs fail asymmetrically too:
> supplying an artifact is reversible and self-revealing, since the next run either decides the item or
> abstains again and the record says which. Rewriting an assertion is neither — the original wording is
> gone, the rewritten one passes, and nobody learns that the sentence was fine and the transcript was
> merely missing.
>
> `underspecified` outranks `jurisdiction` because a seat reaching it has answered question 3 and named
> the hole, while `jurisdiction` is what the ladder returns when nothing was named. They do not
> conflict: a seat saying "not mine" makes no claim about whether anyone else could rule. So where both
> appear, the composed reason is the one carrying a finding, and `jurisdiction` stays what it is at
> every scale — the answer given when no stronger one was earned.
>
> Each seat's own reason is written verbatim into `seatAbstentions` regardless, so the composed reason
> is a routing decision, never a replacement for what the seats said. A panel that split between
> `jurisdiction` and `underspecified` disagreed about question 2 — whether a standard exists out there
> that someone holds — and that is a disagreement worth reading, not one to average away.

From `agents/panel/seat-frame.md`, lines 278 to 309. Why gate 2 exists, its measurement, and the rejected grounding-only rule.

> **Why gate 2 exists, and why it is not a simplification waiting to happen.** Gate 1 already fixes what
> a seat's `pass` means: it is that seat reporting *its own* question satisfied, too narrow to rebut
> another seat's `fail`. Gate 3 has to read `pass` the same way, and once you do, the strength of a lone
> `pass` depends entirely on what the other seats did with the item.
>
> - A `pass` over two other passes: three seats each answered their own question, all three were
>   satisfied, and nobody dissented. The item was looked at from three angles and held on all of them.
> - A `pass` over two abstentions: exactly one seat had standing. The other two looked at the item and
>   said *this is not mine to decide*. Promoting that one answer to the item's verdict silently
>   reclassifies "one seat's narrow question was satisfied" as "the item is fine."
>
> Those two configurations are not the same evidence and must not produce the same byte. The failure is
> measured, not imagined: on a real item two seats abstained on jurisdiction and the third returned
> `pass` while writing, in terms, that the deciding question was not its own — *"whether 'shows'
> survives a default `display: none` is a reading question I have no standing on."* It flagged the
> governing bytes prominently, disclaimed the question, and its `pass` became the item's verdict. The
> item was false. Gate 2 turns that into `abstain`: still wrong about the item, now honest about it,
> and now visible to anyone reading the abstention count.
>
> Measured against ground truth on 15 independently-built items: **false `pass` 1 → 0, and no other item
> moves.** Only the disclaimed item changes verdict.
>
> Gate 2's threshold is the tested one — two abstentions out of the three seats `composer.md` fixes. It
> is *more than one*, not *a majority*: one abstention beside two rulings is the cover working and gate
> 3 keeps it a `pass`. If the seat count ever stops being three, this threshold has to be re-measured
> rather than rescaled by proportion, because what it encodes is "at most one seat declined", and that
> was established at three seats and nowhere else.
>
> **Do not replace this with "only the grounding seat may set the verdict."** That rule was proposed,
> tested, and is wrong. On one item grounding abstained on jurisdiction and both other seats correctly
> passed; grounding-only turns a correct `pass` into an `abstain` and scores 12/15 where gate 2 scores
> 13/15. The defect is not *which* seat ruled — it is *how many declined*.

From `agents/panel/seat-frame.md`, lines 346 to 348. The `passed` boolean in panel output.

> - There is no `passed` boolean. `verdict` is the single authoritative field, and a boolean beside it
>   would be a second representation of one fact that must agree — a drift surface this codebase has
>   already been burned by.

From `agents/panel/seat-frame.md`, lines 369 to 372. Always emitting `seatAbstentions`.

> - **Always emit the key**, as `[]` when no seat abstained. `[]` means nobody abstained; the key
>   *absent* means the writer did not record it. Omitting it when empty collapses those two into one
>   byte and a consumer then reads "not recorded" as zero — the same error as rendering an unknown
>   measurement as `0`.

From `agents/panel/seat-frame.md`, lines 382 to 385. Seats that ruled are not listed.

> - Seats that ruled are not listed. `len(panel.seats) - len(seatAbstentions)` is how many seats ruled
>   on the item, which is the distinction the consumer actually needs: *three seats looked and one
>   ruled* is not *three seats ruled and agreed*, and under the old record both wrote `"verdict":
>   "pass"` and nothing else.

From `agents/panel/seat-frame.md`, lines 390 to 412. Vacuous passes and the two abstention counts.

> - A vacuous pass **stays in `passed` and stays in the `pass_rate` numerator**. It is a pass: the
>   statement is true. Do not net it out, do not move it to `abstained`, do not invent a fourth verdict
>   — all three would break `passed + failed + abstained == total` or restate one fact in two places,
>   and both are gated. The flag plus `summary.vacuous_passes` is what lets a reader discount it, by
>   exactly the argument that applies to abstentions: a 100% pass rate over eleven expectations where
>   three passed vacuously is a different result from 100% over eleven that did not, and the artifact
>   must not render them alike.
> - This is how the vacuity criterion is met without lying about a true statement. *"A universal or
>   negative claim must not pass against an empty artifact"* is aimed at vacuous satisfaction being
>   **counted as evidence the skill worked**, and that is what the flag and the count prevent. Read
>   instead as "return `fail`", it demands a false report on a true statement — which is what happened,
>   once, on measured ground. Reconcile it here and not by re-instating the fail.
>
> **Counts and their invariants.** `summary.seat_abstained` is the sum of `len(seatAbstentions)` over
> every expectation. `summary.vacuous_passes` is the count of entries with `verdict == "pass"` and
> `vacuous == true`, so `vacuous_passes <= passed`. Both are derived and both are cross-checkable in one
> line, like the four counts above them — that is why they are safe here and the retired `passed`
> boolean was not: an aggregate over a set is not a second copy of a per-item fact.
>
> `summary.abstained` counts **expectations**; `summary.seat_abstained` counts **seat returns**. They
> are different units over the same run and they will not agree — on the run this rule was measured
> against, `abstained` is 2 and `seat_abstained` is 11. Anything that makes them agree has lost the
> signal the two counts exist to carry.

From `references/grading-panel.md`, lines 94 to 97. The measured lone pass.

> **Two or more abstentions decide it too, as `abstain`.** A lone `pass` over two abstentions is one
> seat's narrow question promoted to a claim about the item. This was measured: a seat once passed an
> item while stating in terms that it had no standing on the deciding question, and the composition
> made that the verdict.

From `references/grading-panel.md`, lines 117 to 128. Measured limits: assertions that miss, typing disagreement, tool-relative evidence.

> - **It does not fix your assertions.** Measured across two corpora: statements routinely miss the
>   thing the requester actually feared. A rename pattern check passed a run that renamed files in the
>   one directory the request said to leave alone, and every seat found the violation and correctly
>   reported that no statement reached it. The panel will tell you this in `eval_feedback`; nothing
>   counts it for you.
> - **Abstention typing is where careful readers disagree.** Two independent blind readers agreed on
>   13/13 pass-fail items and split on 3 of 4 abstentions. The typing procedure exists to narrow that,
>   and it will not eliminate it.
> - **An `evidence` abstention is relative to the tools in hand.** One reader abstained on a page-count
>   claim because the file format stores no pagination; another opened it in a word processor,
>   repaginated, and ruled. If a seat abstains on evidence, ask whether a tool it lacked would have
>   reached it.

## Open request: carry three panel fields through the aggregator

From `agents/panel/seat-frame.md`, lines 414 to 421. Not filed as an issue from this branch. The aggregator still projects a fixed key set; `references/grading-panel.md` now tells the reader these fields stay in `grading.json`.

> **What the downstream scripts have to do.** `expectations[]` is already carried through whole by
> `aggregate_benchmark.py` and already walked per-entry for `abstainReason`, so `seatAbstentions` and
> `vacuous` arrive with no change to how the file is read — only the counting is new.
> `validate_grading.py` ignores keys it does not know, so nothing here fails validation today; the
> invariants above are stated so they can be enforced rather than assumed. Three fields do **not** reach
> the aggregator on their own, because it projects a fixed key set out of each `grading.json` and none
> of them are in it: `panel`, `summary.seat_abstained`, and `summary.vacuous_passes`. Carrying those
> three is the one change this record asks for from files that are not ours.

## Lineage

From `references/judge-registries.md`, lines 152 to 164. Credit now in skills/better-skill-creator/CREDITS.md.

> ## Lineage
>
> The four-registry structure — Emotional, Logical, Sensorial, Ethical — and the
> `registry.parameter/aspect` form come from the `judge-composition` skill, which distils them from the
> four-judge basic model in the Trellis records. That skill is the origin of the idea and the place to
> read about the wider ceremony.
>
> **The bundle does not depend on it being installed.** Nothing here imports it, no path in this bundle
> resolves into it, and a composer that has never heard of it composes correctly from this file alone.
> The tables above are this bundle's own vocabulary for one domain — grading statements about a run's
> outputs — not a copy of the upstream registries, and they are deliberately narrower. Where this file
> and any outside description differ, **the file the composer was handed wins**, because it is the only
> one the gate and the composition were built against.

From `references/grading-panel.md`, lines 37 to 39.

> The lineage of the four-registry structure is the `judge-composition` skill. Nothing here imports it,
> and a composer that has never heard of it composes correctly from `references/judge-registries.md`
> alone.

## Description optimization: probe isolation, cost and permission modes

From `references/description-optimization.md`, lines 122 to 130. The cost measurement as first recorded.

> **Decide the cost before you start, because the defaults will stop you.** The obvious settings — 20
> queries × 3 runs × 5 iterations — are 300 probes. Measured, that is roughly **$123 on Opus, $27 on
> Sonnet, $6 on Haiku** — figures taken before `--permission-mode` had a default, and not re-measured
> since. The loop projects this and refuses above `--max-cost` (default `10.0`) rather
> than discovering it halfway through, so the full-fat invocation does not run as written unless you
> raise the cap deliberately.
>
> That refusal is the feature. This loop is a genuinely effective way to consume someone's entire quota
> while they are not watching. Show them the projection and let them pick:

From `references/description-optimization.md`, lines 149 to 153. The earlier probe registration.

> **Each probe runs in its own temporary project root.** This matters more than it sounds: an earlier
> version registered its probes in whatever `.claude/` directory it found by walking upward — which
> could be the person's project, their home directory, or a drive root — leaving files behind and
> letting concurrent sessions see them. Isolation also fixed a measurement problem, because probes
> sharing one directory saw each other's entries and scored each other's skills.

From `references/description-optimization.md`, lines 155 to 166. Permission mode wording before the cleanup.

> **A temp root bounds where a session runs, not what it may do — `--permission-mode` is the half that
> does.** Every session this tool launches, probes and the improvement call alike, is driven by text
> that arrived with the skill: the eval set's queries and the SKILL.md body under test. `--permission-mode`
> defaults to `dontAsk`, which the CLI documents as auto-denying any call the session was not
> pre-approved for, and as never waiting for an answer nobody is there to give. What this repository
> does is pass that flag; what the mode then does is documented behaviour, quoted from
> [the permission-modes page](https://code.claude.com/docs/en/permission-modes.md) and not measured here.
> To hand those sessions this machine's permission settings instead, pass `--permission-mode inherit`
> **and** `--allow-host-permissions`; the mode alone is refused before anything is spent, and the opt-in
> alone changes nothing. The same opt-in is what unlocks `acceptEdits`, `auto`, `bypassPermissions` and
> `plan`, several of which hand a session more than inheriting does on a machine whose settings are
> strict.

From `references/description-optimization.md`, lines 174 to 177. Which figures predate the permission-mode default.

> - **A mode changes model behaviour, so it changes the measurement.** Scores are comparable only across
>   runs made under the same mode. Numbers recorded here and in `scripts/run_eval.py` predate this
>   default and were taken with no `--permission-mode` at all; they have not been re-measured, because
>   re-measuring them means paying for the runs. Treat them as the old regime's figures.

From `references/description-optimization.md`, lines 78 to 82. The escaping defect.

>    **All three placeholders need escaping — there is no safe one.** The data block needs script-literal
>    escaping or a query containing `</script>` ends the block early. The name and description land in
>    HTML and need HTML escaping — and the description is *the field most likely to contain markup*,
>    since reviewing descriptions is what this page is for. Escaping only the one that looks dangerous
>    is how this went wrong the first time.

From `references/environments.md`, lines 31 to 41. The permission-mode version check, 2026-08-06, Claude Code 2.1.223.

> One version fact rides on the third row rather than on PATH alone: the optimization scripts pass
> `--permission-mode dontAsk` by default, which `claude --help` lists on 2.1.223. A CLI old enough to
> reject that value fails loudly rather than silently — a probe whose child exits non-zero is recorded
> as an `error`, not as a non-trigger, and on the improvement call the non-zero exit becomes a
> `RuntimeError` that stops the loop. Either way it reads as a broken harness, which is what it is.
>
> `--permission-mode default` is the fallback there, not `manual`: `manual` is only an alias, and it
> "require[s] Claude Code v2.1.200 or later", so a CLI too old for `dontAsk` is likely too old for
> `manual` too. `default` is the config-value spelling of the same mode and has no version floor.
> (Checked 2026-08-06 on 2.1.223: `claude --permission-mode default --help` exits 0, though `claude
> --help` does not list `default` among the choices it prints.)

## Packaging and distribution

From `references/distribution.md`, lines 85 to 93. The `.skill` extension test.

> You will see `.skill` referenced in older tooling and older instructions. **Nothing consumes it.**
>
> Tested directly: byte-identical archives, one named `.zip` and one named `.skill`. The `.zip` installs.
> The `.skill` produces `Unknown command`, exit 0, no diagnostic. The extension appears in no Claude Code
> documentation, no platform documentation, no help-center article, and no string in the shipped binary.
>
> So `package_skill.py` emits `.zip`. If you have received a `.skill` file from somewhere, rename it and
> inspect it — it is almost certainly a zip, though whether it is *shaped* right for the route you want
> is a separate question worth checking before you rely on it.

From `SKILL.md`, lines 340 to 342. Why the packager prints its include and exclude report.

> For claude.ai, the API, or wider sharing, run `python -m scripts.package_skill <path-to-skill>` and
> read what it reports including and excluding — that report exists because packagers silently sweeping
> up `.env` files were shipping people's secrets. `references/distribution.md` has every route.

## Workspace and aggregation history

From `SKILL.md`, lines 172 to 173. The `run-<K>` level.

> That `run-<K>` level is what lets repeated runs mean anything, and its absence used to make the
> aggregator silently find nothing.

From `SKILL.md`, lines 221 to 221. Preflight.

> Cheap, and it refuses early. Layout problems used to surface only after the whole budget was spent.

From `references/schemas.md`, lines 663 to 668. Why a surviving baseline is never promoted to primary.

> Promotion is the tempting behaviour and it is the wrong one. A promoted survivor produces an artifact
> that reads as a perfectly ordinary single-configuration result: one column, real numbers, nothing
> visibly missing. Someone skimming it has no reason to suspect the comparison lost half its data — and
> the half it lost is the half the whole run existed to measure. Leaving `primary` null makes the hole
> the first thing in the file. If a workspace really is a single-configuration record, say so
> explicitly with `--primary` / `--baseline` rather than letting the aggregator infer it.

From `references/schemas.md`, lines 678 to 680. Why polarity lives in one place.

> That declaration lives in exactly one place: `run_summary.delta.<metric>.polarity`. There is no
> top-level polarity map. Two copies of the same fact are a drift surface, and per-delta is the form a
> renderer actually consumes.

From `references/schemas.md`, lines 811 to 815. Notes routing, verified.

>   - **A hand edit to `benchmark.json` is silently lost.** The next aggregation overwrites the object
>     it was made to. Verified: hand-setting `notes` and re-running without `--notes` returns `[]`.
>   - **A notes file that is never passed to `--notes` has no reader at all.** The panel stays blank
>     and the pass produced nothing. Verified: `## Notes` appears in `benchmark.md` after a `--notes`
>     run and disappears again on the next plain re-aggregation.

From `references/schemas.md`, lines 1057 to 1061. Why the prompt-contract test exists.

> That check exists because `agents/` is the one part of the bundle no program reads. Nothing imported
> it, nothing validated it, and this section had already drifted once — the audit fields were added to
> the key file while the example here still showed two. Renaming a rubric criterion, adding a key, or
> dropping one now fails a test that names the exact path, instead of surviving until someone reads
> both files side by side.

From `references/schemas.md`, lines 1229 to 1232. A paragraph that went stale.

> It covers field names and nesting, not prose. A sentence in this document can still contradict the
> mechanism it describes without failing anything — which is exactly how the analyst-notes paragraph in
> [§7](../../skills/better-skill-creator/references/schemas.md#7-benchmarkjson-and-benchmarkmd) went stale. When you change a shape, change it in the prompt,
> here, and in the consumer, then run that command.

From `references/schemas.md`, lines 535 to 536. The superseded claim that a wrong field name aggregates to a wrong number; the aggregator now excludes the run.

> Run it before aggregating; a wrong field name does not raise on its own, it aggregates to a clean,
> plausible, wrong number.

## Plugin skill copies

From `references/how-skills-load.md`, lines 116 to 123. Superseded: the copy does not shadow the plugin skill; plugin skills are namespaced and both stay listed.

> ## Editing a skill that a plugin installed
>
> A skill living under `~/.claude/plugins/cache/…` is not your file. Editing it appears to work — the
> change takes effect live in the session — and is then **wiped by the next plugin update**, with no
> warning.
>
> Copy it to `~/.claude/skills/<name>/` (personal) or the project's `.claude/skills/<name>/` first, which
> also shadows the plugin copy. Then edit the copy, and tell the user you did and why.

From `references/environments.md`, lines 117 to 121.

> **Check whether it's plugin-managed first.** A skill under `~/.claude/plugins/cache/` is not the
> person's file. Edits there take effect live, which makes them look durable, and then get wiped
> wholesale by the next plugin update with no warning. Fork it to somewhere they control —
> `~/.claude/skills/<name>/` for personal use, or the project's `.claude/skills/<name>/` — which also
> shadows the plugin copy. Tell them you did this and why; discovering it later costs an afternoon.
