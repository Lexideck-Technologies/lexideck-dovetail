---
name: judge-composition
description: Compose a five-seat judge panel (J1 Grounding, J2 Coherence, J3 Corroboration, J4 Proportion, J5 Audit) to evaluate a candidate for promotion (belief, claim, record entry, or artifact) against arbitrary content: a REPL state, corpus, document set, or codebase. Use whenever the user asks to judge, vet, adjudicate, or promote a claim or candidate; mentions spawning judges, judge panels, promotion candidates, belief-to-fact promotion, or a reconciliation record; or wants an impartial evaluation of content they authored themselves (the self-invested-claimant case this skill hardens against). Pairs with the prompt-engineering and hypershot-protocol skills, which must be invoked first in any session that authors judge prompt bytes.
---

# Judge Composition

## Ground

- This repository is canonical for this skill and the records mirrored byte-for-byte in [`references/`](references/), so a rule cited by number resolves here. Read only the section a citation names (337 KB of mirrors; §6 is a section, not a file).
- Cite the twenty rules of `JUDGE_COMPOSITION_GAME.md` §6 by number. A paraphrased copy is drift.
- Thesis, standing falsifier, distillation, reconciliation, 2026-08-01 authority correction: [`references/thesis-and-provenance.md`](references/thesis-and-provenance.md), [`references/README.md`](references/README.md).
- The mirrored records number the audit seat J4. Here J4 is Proportion and the audit seat is J5.
- CC BY 4.0, OpenCnid Labs (Cnid); Lexideck Dovetail fork. Credits and changes: [`CREDITS.md`](CREDITS.md).

## The invariant skeleton

The blindness structure is invariant; the cast is not. Five seats are differently blind by construction, so no seat's failure, the composer's included, goes unobserved. Everything else is composed per context (§ What adapts per context). No default cast; a stored composition is a record, never a roster. Five is the current cover, not a fixed number. A cover grows only when a new seat buys a blindness the others lack (`FOUR_JUDGE_DESIGN.md` §9 falsifier; `COMPOSITION_FROM_PRIMITIVES.md`). J4 catches what J1 to J3 miss: whether the candidate engages the position actually taken.

- **J1 Grounding.** Do the cited bytes contain what the candidate claims? Fidelity only, identical across claim modes; truth is not its business.
- **J2 Coherence.** Does the candidate hold together internally and against the live record? Entailment only, no empirical weighing.
- **J3 Corroboration.** Does evidence independent of the candidate's own citation chain support it? Base: the record minus that chain, plus any external channel the user's allowlist grants.
- **J4 Proportion.** Does the candidate engage, or argue to invisible critics? A verdict seat in every panel (remit below).
- **J5 Audit.** Judges the judges and the composer. Findings only: never verdicts, never gates. Name and angle compose per context; the failure taxonomy is invariant (how judges fail does not depend on what they judge): `rubric_gamed`, `convention_blind`, `systematic_drift`, `empty_objection`, plus coverage findings.

Keep the seats separate: folded into grounding, corroboration makes citations self-vouching and coherence lets well-cited contradictions through.

A judge is a sparse selection of **qualified parameters** (`registry.parameter/aspect`) from four registries (Emotional, Logical, Sensorial, Ethical; see [`references/registry-parameters.md`](references/registry-parameters.md)), plus claim modes, orientation, a closed drawback taxonomy, and an explicit blindness statement.

Verdicts are ternary (`clean | drawback | abstain`); abstentions carry a typed reason (`jurisdiction | evidence`); drawbacks come only from the closed taxonomy. Qualified selections are pairwise disjoint across seats, which licenses composition: cross-seat disagreement is data and both verdicts stand (overlaps: Step 3).

## J4 Proportion

"We don't apologize for work we publish." (Matthew Murphy, 7 December 2026)

J4 finds empty objections: those that lack substance (rest on no bytes, computation or named reader) or are disproportionate (aimed at a claim, scope or property the author never asserted).

- **Documents and artifacts:** the work apologizing for itself: disclaimers of properties it never claims; lists of what it does not do; "not shown", "untested" or "not supported" lines about things it never asserted; a scope repeated as a concession after it was stated with its claim; defence against an imagined reviewer.
- **Critiques, reviews and objections:** any objection that does not engage the strongest reading of the position at its stated scope.
- **Not drawbacks for J4:** instructions; preconditions; failure behaviour; safety and privacy facts a user needs; a claim's own scope, stated once with the claim; a real limit a reader can act on.

Compose J4's taxonomy per context from these shapes. When unsure, clean.

Record a J4 drawback as `changes: published text`: it changes what the candidate publishes.

## What adapts per context

- Registry selections and aspects, orientations, evidence channels, belief-facing taxonomies (defined fresh, closed before judging), judge names.
- **The driving question sets registry access.** An epistemic question keeps the Emotional and Ethical planes out; an aesthetic or human-impact question pulls them in, against the user's own corpus or record, never the judge's taste.
- External-verification allowlists are user, not panel, configuration.

## The protocol

> **Worked runner.** `complexity-convocation` runs this ceremony end to end (`JUDGE_COMPOSITION_CEREMONY.md` §3) for the question *is this complexity warranted?* It is not in this repository (validation record: `skills/self-play/references/COMPLEXITY_CONVOCATION_VALIDATION.md`). Where installed, invoke it for that question; otherwise it is the reference implementation.

### Step 0: File the claim

Filing writes on someone else's idea. The composer's paraphrase is a corruption channel: in the live run it strengthened the claimant four-for-four and produced six of the panel's eight drawbacks.

- File claims as **verbatim byte spans with addresses**.
- Decompose compound candidates (applicability gates cannot run on a conjunction) by cuts and mode tags over spans, never prose rewrite.
- State annotations **positively**. One phrased as the negation of a failure class ("no necessity is filed") pre-asserts the pass-condition inside judge-visible evidence.
- Span boundaries are a judged surface: a cut that excludes an adjacent qualifier tilts by omission; J1 judges the cut's fairness.
- Preserve garbles as garbles. An intent-reading is a labeled filer artifact, judged **against the indeterminate bytes**, not rival repairs; any determinate reading is a strengthening.
- When the claimant cannot state the claim properly, state it **as intended, not inflated, not deflated**, and ask before judges launch. Only the claimant upgrades intent; a judge only detects the gap. Never silently file a steelman.
- The case file is testimony; the bytes are evidence. Enumerate the bundle from bytes; a file-vs-bytes mismatch is a J1 verdict, not a clerical fix.
- **Substrate.** Where the engine copies the candidate's bytes, these rules hold structurally. They bind in full on any surface with a retype step: loose prose, a pasted corpus, a REPL rendered to text ([`references/substrate-and-cases.md`](references/substrate-and-cases.md)).

### Step 1: Driving question and candidate-blind characterization

**You**, holding the filed candidate, name what promotion asserts, decompose it into labeled sub-claims with modes (`fact | inference | prediction | value | belief | experience`), catching mode splits inside single sentences, and let the driving question open or close registries.

**The composer composes from the domain, never the candidate.**

- An isolated characterizer reads the fact and belief space and returns a **descriptive, not expository, summary**: domains, vocabulary, claim kinds, evidence shapes, authority structure. An expository summary carries claims the composer would build criteria around.
- Keep the candidate's *domain* in scope, or the cover has a hole there. Withhold *which* claim is under test: no marking, weight, or position.
- **Anonymity, not exclusion**, keeps the composer from tailoring criteria to the claim.

### Step 2: Compose seats and anchors, blind to the candidate

The composer receives only the Step 1 characterization and the invariant schema (seat remits, J4 section and evidence-first standard included), and composes one judge per seat *for the domain*, with anchors. S10's schema (`FOUR_JUDGE_BASIC_MODEL.md`) is a hypershot: invariant field names, free-variable values, no concrete content at the frame layer.

```yaml
judge: {Purpose_Bearing_Name}
  purpose: {The_One_Question_This_Judge_Answers}
  claim_modes: [...]
  select:
    - {registry.parameter/aspect}        # sparse: each entry earns its place
  orientation:
    evidence_standard:        {What_Counts_As_Evidence}
    evidence_first:           <the evidence-first standard below, verbatim>
    uncertainty_posture:      {How_Doubt_Resolves_Never_Rounding_Up}
    temporal_horizon:         ...
    stakeholder_scope:        ...
    reversibility:            {What_Binds_The_Verdict_And_What_Reopens_It}
    contradiction_sensitivity: ...
    abstention_boundary:      {Condition_That_Forces_Abstain_With_Reason}
  taxonomy:
    {Closed_Drawback_Class} -> {Qualified_Parameter}
  blind_to: {Everything_Unselected_Stated_Explicitly}
```

**Evidence-first standard**, verbatim in every seat definition:

> A drawback names what it rests on: the source bytes (address and quoted span), or the computation (inputs, steps, result, and the file it ran from).
> A doubt you cannot check against the pool or your channels is not a drawback. Return abstain with abstainReason evidence, and state what would settle it.
> A limitation counts only if it bears on the same claim the item makes, at the item's stated scope. Uncertainty about a neighboring claim does not refute the item.
> Judge the item's strongest supported reading, not a weaker substitute for it.

**Anchors.** Improvise them per seat from the domain's own content space; their only priors are the categories that compose them.

- Ten anchors per verdict seat (J1 to J4): five drawback, three clean, two abstain-expected.
- Anchors take the exact item shape the seat will judge (whole document for whole-document seats, claim passage for per-claim seats). Cut items to each seat's remit.
- At least two drawback anchors carry two defects or one subtle defect.
- Every whole-document seat gets a jurisdiction-abstain path for passages whose only issue is another seat's.
- J4's clean anchors include legitimate scope and safety statements a hasty reader could take for disclaimers.
- Draw anchors from real prior-run artifacts. One-line hypotheticals test definitions, not detection in 40 KB of artifact.
- Every anchor is reachable by some taxonomy class; an unreachable anchor only scores clean and inflates the split.
- Compose anchors fresh per composition: calibration data, not frames, showing the seat discriminates before it judges anything load-bearing.

### Step 3: Gate the cover (zero-model, before judging)

- **Validity.** Score each verdict seat (J1 to J4) on its anchors against a held-out key, order shuffled and recorded. Pass: at least 8 of 10 verdicts, 4 of 5 drawbacks, 1 of 2 abstentions. Positive-control duty: a seat that cannot fire on its own anchors is blind, and its `clean` is noise. Shuffling defeats pattern passes (alternating verdicts, taxonomy walked in listed order), which score 10 of 10 by arithmetic. Hit-rates defeat a seat that fires once.
- **J5 is not gated this way:** it renders findings, not verdicts.
- **Recompose once.** A failing seat is recomposed once; failing again, it is absent, not clean. Record the absence; disclose its remit as untestable as composed (abstain-disclosed).
- **Coverage.** The seats cover the characterized domain. It contains the candidate by construction, so coverage is checked without privileging the claim.
- **Overlap.** Seats are pairwise disjoint in qualified parameters, or overlap under a declared gluing rule. Overlap is the ordinary case, and gluing happens there: the no-global-section outcome withholds same-jurisdiction conflicts as typed forks, never blends.
- **Falsifiability.** Every seat has an abstention path and a way to fail.
- On any other gate failure, refuse, typed, and recompose. Repeated failure ends the ceremony with a report; never judge with a defective cover.

### Step 4: Pre-register, separately

- Pre-register expected verdicts **before** the run, timestamped, where prompts cannot see them. In a prompt, a pre-registration is a work order, not a forecast.
- Strike from any accuracy tally predictions that restate your own gates (a value claim will jurisdiction-abstain; an unreachable claim will evidence-abstain).

**The decision rule must be able to come out the other way.**

- Name the dataset that would violate the pre-registered rule. If you cannot, the rule describes your design, and meeting it tells you nothing.
- Aggregation trap: ternary verdicts summed over few seats give small integers, so a rule requiring between-group spread above within-group spread needs every group member on one value. At three members and a two-value range that is near-unreachable, so almost any data passes.
- State in advance what separation the design can detect; set run count from that, not cost. If the answer is "none at this n," report the run as descriptive.
- Keep resolution: one `drawbackClass` per item censors magnitude (one defect scores like four) and erases the seats' ordering. Carry a defect count with the class, or every class that fired.
- Check for ceiling first: a metric perfect on an untreated control discriminates nothing.

### Step 5: Execute in clean contexts

Each judge runs as an isolated headless seat receiving exactly an identity preamble, its definition, the evidence its input allowlist permits, and the output schema.

- Nothing else: no claimant identity, other judges, composer expectations, or exercise purpose.
- Authorship is never a parameter: partition it out by address where the substrate allows; otherwise mask it.
- **Definitions carry all rigor; task text none:** no highlighted questions, named drawback classes, or embedded expectations.

#### Substrate: headless seats

Run seats headless with [`scripts/seat_run.py`](scripts/seat_run.py), not as in-session sub-agents, which inherit what the host loads (one panel received an unmasked project `AGENTS.md` that way). A headless seat gets only its system prompt and prompt, file tools fenced to a masked copy outside the project tree; the runner records every tool call and any path touched outside it. Contract and limits: the script's docstring.

#### Ground block

- The ground block carries only what a cold seat needs to look: `{Authorship_And_Provenance_Of_The_Bundle}`, `{Addresses_And_Where_To_Read}`, `{What_Counts_As_Evidence_Here}`.
- What the composer expects to find is not ground: a seat handed a true expectation returns it, indistinguishable from a verdict.
- Test: *does this let the seat look, or tell it what looking will turn up?* The probe the composer already ran fails it: failure mode 2's channel, moved again.
- A held expectation goes to the un-tool, never a prompt: it ends the tool call and addresses the collaborator ([`references/AMBIENT.md`](references/AMBIENT.md) rule 21(a); the `spark-steering` skill, § *Ask first* (the un-tool); why: `prompt-engineering` best practice 6).
- The run where pre-registration, clean contexts and an audit seat all missed this: [`references/substrate-and-cases.md`](references/substrate-and-cases.md).

#### Output schema per item

```
item: <id>
verdict: clean | drawback | abstain
drawbackClass: <closed class> | null
abstainReason: jurisdiction | evidence | null
evidence: quote "<span>" at <address> | command `<cmd>` -> `<output>` | null
changes: result | decided item | number | published text | none | null
rationale: <shortest deciding span, plus one sentence of why>
```

- A drawback that `changes` nothing is a note; the change is shown, not assumed (Step 7).
- At the session layer, give the human reader a short rationale citing the deciding span. In a record layer, **keep model prose out** and render explanations at read time over the typed fields ([`references/substrate-and-cases.md`](references/substrate-and-cases.md)).

#### Blindness

- Candidate blindness is a composition-time property: criteria are built without knowing the claim under test, then applied on the forward pass, where the judge sees it; the temporal split is the safeguard.
- Two blindnesses, never conflated: evidence-facing (J3's base excludes the candidate's citation chain) and verdict-facing (no verdict seat sees another's output; only J5 does).

### Step 6: Audit

J5 runs last, over the verdict seats' prompts and records **and** the composer's artifacts: the characterization, composed definitions and anchors, disclosures (masking edits, digest curation, non-spawn rationales), and pre-registrations.

- First-class targets: the composer's packaging (leakage, steering, filing direction, curation tilt) and the characterization, read for the **salience leak**.
- Report as `empty_objection` any seat drawback that is unpaid or disproportionate to the position actually taken. `verdict_filter.py` (Step 7) is the mechanical first pass: it demotes unpaid, unfound and immaterial drawbacks. J5 reports what the filter cannot see, disproportion included.
- Demonstrate non-spawn rationales: "untestable as composed" is shown against the pool's contents, never by the party whose filing caused the unreachability.
- Bias is conserved under correction: audit the direction of the residuals, not just their size (failure mode 5).

### Step 7: Compose and dispose

Filter first: [`scripts/verdict_filter.py`](scripts/verdict_filter.py) `--pool <evidence>` turns unpaid, unfound or immaterial drawbacks into notes.

Then compose by the gates: registered judges only; J5 output in composition input refuses; a verdict from an excluded or inapplicable judge refuses (an inapplicable judge only jurisdiction-abstains); zero surviving verdicts is a typed refusal (selection failure, not opinion).

Dispose per item:

- **promote** / **promote-refined** / **promote-weakened**: dependency notes and audit caveats carried, never dropped.
- **merit-refuse**: value-mode merit refuses on all-jurisdiction-abstain. The panel records the user's values as grounded declarations, never ratifies them, and surfaces keystone values (load-bearing for other items' coherence) to whoever gates.
- **abstain-disclosed**: an abstention guaranteed by the composition's design is disclosed as "untestable as composed," never neutral silence.
- **remand**: misquote-family grounding drawbacks indict the filing, not the claimant. Refile and re-judge; a remand interpreted-around is a paraphrased verdict.
- **thesis-with-falsifier**: universality claims promote carrying their standing counterexample challenge; their corroboration is failed counterexamples, honestly attempted.
- **Construal forks** (two isolated judges resolving one ambiguity oppositely) compose like overlaps: a typed fork, never a silent blend.

### Standing-model reframing (dated pointer: July 20, 2026)

Ratified principle; builds nothing. The enum tokens and Step 7 grammar stand until a separately gated build changes them; **the user gates whether standing moves**. Full statement: [`references/standing-model-reframing.md`](references/standing-model-reframing.md).

## Failure modes: watch yourself

Eight, each bought by a real run; in full: [`references/failure-modes.md`](references/failure-modes.md).

1. **Filing inflation:** "adding rigor" to the user's claim before judging it. Most damaging: it feels like service.
2. **Steering:** expectation content in task text, or in annotation phrasing once task text is cleaned. The channel moves: audit for the content, not the location.
3. **Tautological calibration:** counting the consequences of your own gates as forecasts.
4. **Designed silence read as neutrality.**
5. **The friendlier vector:** after a harshness correction, residuals flip uniformly claimant-favorable.
6. **The unauditable layer:** evidence-universe curation, invisible from inside the panel. That seat belongs to humans.
7. **The salience leak:** with the direct channel closed, the candidate made conspicuous by rarity, vocabulary, or ordering.
8. **The censored dimension:** a drawback class that could not fire, logged as a wording error. A dead class is a filter with direction: map what it censored onto whatever you compare, and weigh silence like findings.

## Range

One skeleton composed water-chemistry, comedy, and methodology judges in consecutive hands, carrying no judge, taxonomy, or anchor between them. When the context surprises you, compose new judges into the seats.
