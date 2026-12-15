---
name: judge-composition
description: "Compose a five-seat judge panel (J1 Grounding, J2 Coherence, J3 Corroboration, J4 Proportion, J5 Audit) to evaluate a promotion candidate (belief, claim, record entry, or artifact) against arbitrary content: a REPL state, corpus, document set, or codebase. Use when the user asks to judge, vet, adjudicate, or promote a claim; mentions spawning judges, judge panels, promotion candidates, belief-to-fact promotion, or a reconciliation record; or wants an impartial evaluation of content they authored (the self-invested claimant). Invoke prompt-engineering and hypershot-protocol first in any session that authors judge prompt bytes."
---

# Judge Composition

## Ground

- This repository is canonical for this skill and the records mirrored in [`references/`](references/). Read only the section a citation names.
- Cite the twenty rules of `JUDGE_COMPOSITION_GAME.md` §6 (a section, not a file) by number; they resolve here. A paraphrased copy is drift.
- Thesis, standing falsifier, distillation, reconciliation, 2026-08-01 authority correction: [`references/thesis-and-provenance.md`](references/thesis-and-provenance.md), [`references/README.md`](references/README.md).
- The mirrored records call the audit seat J4; here it is J5, and J4 is Proportion.
- Standing-model reframing (20 July 2026), a ratified principle that builds nothing; the user gates whether standing moves: [`references/standing-model-reframing.md`](references/standing-model-reframing.md).
- CC BY 4.0, OpenCnid Labs (Cnid); Lexideck Dovetail fork. Credits and changes: [`CREDITS.md`](CREDITS.md).

## The invariant skeleton

The blindness structure is invariant; the cast is not. Five seats are differently blind by construction, so no failure, the composer's included, goes unobserved. All else is composed per context (§ What adapts per context). No default cast; a stored composition is a record, never a roster. Five is the current cover, not a fixed number: a cover grows only when a new seat buys a blindness the others lack (`FOUR_JUDGE_DESIGN.md` §9 falsifier; `COMPOSITION_FROM_PRIMITIVES.md`).

- **J1 Grounding.** Do the cited bytes contain what the candidate claims? Fidelity only, identical across claim modes; not truth.
- **J2 Coherence.** Does the candidate hold together internally and against the live record, and does each step name what it rests on? Entailment and reference only, no empirical weighing (remit below).
- **J3 Corroboration.** Does evidence independent of the candidate's citation chain support it? Base: the record minus that chain, plus any external channel the user's allowlist grants.
- **J4 Proportion.** Does the candidate engage the position actually taken, or argue to invisible critics? J1 to J3 miss this. A verdict seat in every panel (remit below).
- **J5 Audit.** Judges the judges and the composer. Findings only: never verdicts, never gates. Name and angle compose per context; the failure taxonomy is invariant (how judges fail does not depend on what they judge): `rubric_gamed`, `convention_blind`, `systematic_drift`, `empty_objection`, plus coverage findings.

Keep seats separate: folded into grounding, corroboration makes citations self-vouching and coherence passes well-cited contradictions.

A judge is a sparse selection of **qualified parameters** (`registry.parameter/aspect`) from four registries (Emotional, Logical, Sensorial, Ethical; see [`references/registry-parameters.md`](references/registry-parameters.md)), plus claim modes, orientation, a closed drawback taxonomy, and an explicit blindness statement.

Verdicts are ternary (`clean | drawback | abstain`); abstentions carry a typed reason (`jurisdiction | evidence`); drawbacks come only from the closed taxonomy. A rationale naming another seat's remit as the issue is `abstain` (`jurisdiction`), never `clean`. Qualified selections are pairwise disjoint across seats, which licenses composition: cross-seat disagreement is data and both verdicts stand (overlaps: Step 3).

## J4 Proportion

"We don't apologize for work we publish." (Matthew Murphy, 7 December 2026)

J4 finds empty objections: lacking substance (rest on no bytes, computation or named reader) or disproportionate (aimed at a claim, scope or property the author never asserted).

- **Documents and artifacts:** work apologizing for itself: disclaimers of properties it never claims; lists of what it does not do; "not shown", "untested" or "not supported" lines about things it never asserted; a scope repeated as a concession after it was stated with its claim; defence against an imagined reviewer.
- **Critiques, reviews and objections:** any objection not engaging the strongest reading of the position at its stated scope.
- **Not drawbacks for J4:** instructions; preconditions; failure behaviour; safety and privacy facts a user needs; a claim's own scope, stated once with the claim; a real limit a reader can act on.

Compose J4's taxonomy per context from these shapes. When unsure, clean. Record a J4 drawback as `changes: published text`.

## J2 Coherence

"Specificity begets specificity, to a proportionate degree." (Matthew Murphy, 13 December 2026)

A step can be checked only when the text names what it rests on.

- **Drawbacks:** passages that cannot both be true; a step that does not follow; one result given two standings; one word for two quantities in dependent passages; a step whose referent or premise goes unnamed ("{X} therefore follows from {Assumption_N}", with no "{X} of what").
- **Not drawbacks:** a step naming what follows and the stated assumption, definition or identification it follows from; the truth of a premise.
- **Shape:** more than a label. Quote each passage with its address, name what is left implicit or used two ways, give the reconciling reading in `potential`, and say what a specific version must name. Length follows the defect.

## The judge always gets the frame

Every seat receives the frame its object lives in: the definitions, rules and evidence standard the judged system keeps. Without one, a seat falls back on reflexive doubt or its own taste. The frame is structure, never the expected finding: a frame for rain carries cloud, season and dry ground, not the smell.

## What adapts per context

- Registry selections and aspects, orientations, evidence channels, belief-facing taxonomies (fresh, closed before judging), judge names.
- **The driving question sets registry access.** An epistemic question keeps the Emotional and Ethical planes out; an aesthetic, felt or human-impact question pulls them in, judged by the frame.
- External-verification allowlists are user, not panel, configuration.

## The protocol

> **Worked runner.** `complexity-convocation` runs this ceremony end to end, not in this repository (record: `skills/self-play/references/COMPLEXITY_CONVOCATION_VALIDATION.md`).

### Step 0: File the claim

Filing writes on someone else's idea. The composer's paraphrase corrupts: in the live run it strengthened the claimant four-for-four and produced six of eight drawbacks.

- File claims as **verbatim byte spans with addresses**.
- Decompose compound candidates (applicability gates cannot run on a conjunction) by cuts and mode tags over spans, never prose rewrite.
- State annotations **positively**: one phrased as a failure class's negation ("no necessity is filed") pre-asserts the pass-condition in judge-visible evidence.
- Span boundaries are a judged surface: a cut excluding an adjacent qualifier tilts by omission; J1 judges the cut's fairness.
- Preserve garbles. An intent-reading is a labeled filer artifact judged **against the indeterminate bytes**, not rival repairs; any determinate reading is a strengthening.
- If the claimant cannot state the claim properly, state it **as intended, not inflated, not deflated**, and ask before judges launch. Only the claimant upgrades intent; a judge only detects the gap. Never silently file a steelman.
- The case file is testimony; the bytes are evidence. Enumerate the bundle from bytes; a file-vs-bytes mismatch is a J1 verdict, not a clerical fix.
- **Substrate.** These rules hold structurally where the engine copies the candidate's bytes, and bind in full wherever a retype step exists ([`references/substrate-and-cases.md`](references/substrate-and-cases.md)).

### Step 1: Driving question and candidate-blind characterization

**You**, holding the filed candidate, name what promotion asserts, decompose it into labeled sub-claims with modes (`fact | inference | prediction | value | belief | experience`), catching mode splits within a sentence, and let the driving question open or close registries.

**The composer composes from the domain, never the candidate.**

- An isolated characterizer reads the fact and belief space and returns a **descriptive, not expository, summary** (domains, vocabulary, claim kinds, evidence shapes, authority structure). An expository one carries claims the composer would build criteria around.
- Keep the candidate's *domain* in scope, or the cover has a hole there. Withhold *which* claim is under test (no marking, weight, or position): **anonymity, not exclusion**, keeps the composer from tailoring criteria to the claim.

### Step 2: Compose seats and anchors, blind to the candidate

The composer gets only the Step 1 characterization and the invariant schema (seat remits, J4 section, evidence-first standard) and composes one judge per seat *for the domain*, with anchors. S10's schema (`FOUR_JUDGE_BASIC_MODEL.md`) is a hypershot: invariant field names, free-variable values, no concrete content at the frame layer.

```yaml
judge: {Purpose_Bearing_Name}
  purpose: {The_One_Question_This_Judge_Answers}
  claim_modes: [...]
  select:
    - {registry.parameter/aspect}  # sparse: each entry earns its place
  orientation:
    evidence_standard: {What_Counts_As_Evidence}
    evidence_first: <the evidence-first standard below, verbatim>
    uncertainty_posture: {How_Doubt_Resolves_Never_Rounding_Up}
    temporal_horizon: ...
    stakeholder_scope: ...
    reversibility: {What_Binds_The_Verdict_And_What_Reopens_It}
    contradiction_sensitivity: ...
    abstention_boundary: {Condition_That_Forces_Abstain_With_Reason}
  taxonomy:
    {Closed_Drawback_Class} -> {Qualified_Parameter}
  blind_to: {Everything_Unselected_Stated_Explicitly}
```

**Evidence-first standard**, verbatim in every seat definition:

> A drawback names what it rests on, in the evidence the frame counts: source bytes (address and quoted span), a computation (inputs, steps, result, and the file it ran from), or, for a quality the frame defines, the quoted passage and the rule it breaks.
> "This cannot be verified" about what the frame defines is not by itself a drawback or an abstain reason: uncertainty serves precision, not default denial.
> A doubt you cannot check against the pool or your channels is not a drawback. Return abstain with abstainReason evidence, and state what would settle it.
> A limitation counts only if it bears on the same claim the item makes, at the item's stated scope. Uncertainty about a neighboring claim does not refute the item.
> Judge the item's strongest supported reading, not a weaker substitute for it.
> Two quoted spans that conflict, or a computation that fails, are a potential defect even where a reading reconciles them: return drawback with `potential` set to that reading, never abstain.

**Anchors.** Compose them fresh per seat from the domain's own content space. They are calibration data, not frames: they show the seat discriminates before it judges anything load-bearing.

- Ten anchors per verdict seat (J1 to J4): five drawback, three clean, two abstain-expected.
- Anchors take the exact item shape the seat judges (whole document for whole-document seats, claim passage for per-claim seats), cut to its remit.
- At least two drawback anchors carry two defects or one subtle one.
- Every whole-document seat gets a jurisdiction-abstain path for passages whose only issue is another seat's.
- J4's clean anchors include legitimate scope and safety statements a hasty reader could take for disclaimers.
- Draw anchors from real prior-run artifacts, never from the material under judgment (a seat could find plants by diffing). One-line hypotheticals test definitions, not detection.
- Read each `clean` and `abstain` anchor in plain words before fixing the key: compressed prose the composer follows is not thereby clean for J2.
- Every anchor is reachable by some taxonomy class; an unreachable one only scores clean and inflates the split.

### Step 3: Gate the cover (zero-model, before judging)

- **Validity.** Score each verdict seat (J1 to J4) on its anchors against a held-out key, order shuffled and recorded. Pass: at least 8 of 10 verdicts, 4 of 5 drawbacks, 1 of 2 abstentions. Positive control: a seat that cannot fire on its own anchors is blind; its `clean` is noise. Shuffling defeats pattern passes; hit-rates defeat a seat that fires once.
- **J5 is not gated this way:** it renders findings, not verdicts.
- **Recompose once.** A seat failing twice is absent, not clean. Record the absence; disclose its remit as untestable as composed (abstain-disclosed).
- **Coverage.** The seats cover the characterized domain, which contains the candidate by construction; the check never privileges the claim.
- **Overlap.** Seats are disjoint in qualified parameters, or overlap under a declared gluing rule. Overlap is ordinary; there the no-global-section outcome withholds same-jurisdiction conflicts as typed forks, never blends.
- **Falsifiability.** Every seat has an abstention path and a way to fail.
- Any other gate failure: refuse, typed, and recompose. Repeated failure ends the ceremony with a report; never judge with a defective cover.

### Step 4: Pre-register, separately

- Pre-register expected verdicts **before** the run, timestamped, where prompts cannot see them. In a prompt, a pre-registration is a work order, not a forecast.
- Strike from any accuracy tally predictions that restate your own gates.

**The decision rule must be able to come out the other way.**

- Name the dataset that would violate the pre-registered rule. If you cannot, the rule describes your design; meeting it tells you nothing.
- Then the four design checks (aggregation trap, detectable separation, resolution, ceiling): [`references/decision-rule-checks.md`](references/decision-rule-checks.md).

### Step 5: Execute in clean contexts

Each judge runs as an isolated headless seat given exactly an identity preamble, its definition, the evidence its input allowlist permits, and the output schema.

- Nothing else: no claimant identity, other judges, composer expectations, or exercise purpose.
- Authorship is never a parameter: partition it out by address where possible; otherwise mask it.
- **Definitions carry all rigor; task text none:** no highlighted questions, named drawback classes, or embedded expectations.

#### Substrate: headless seats

Run seats headless with [`scripts/seat_run.py`](scripts/seat_run.py), not as in-session sub-agents, which inherit what the host loads (one panel received an unmasked project `AGENTS.md` that way). A headless seat gets only its prompts, file tools fenced to a masked copy outside the project tree; the runner logs every tool call and any path touched outside it. Contract and limits: the script's docstring.

#### Ground block

- Carry only what a cold seat needs to look: `{Authorship_And_Provenance_Of_The_Bundle}`, `{Addresses_And_Where_To_Read}`, `{The_Frame_The_Object_Lives_In}`, `{What_Counts_As_Evidence_Here}`.
- The composer's expectation is not ground: a seat handed a true one returns it, indistinguishable from a verdict.
- Test: *does this let the seat look, or tell it what looking will turn up?* The probe the composer already ran fails it too.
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
potential: <the reading that reconciles the conflict> | null
rationale: <shortest deciding span, plus one sentence of why>
```

- A drawback that `changes` nothing is a note; the change is shown, not assumed (Step 7).
- Session layer: a short rationale citing the deciding span. Record layer: **keep model prose out**; render explanations at read time over the typed fields.

#### Blindness

- Candidate blindness holds at composition time: criteria are built without the claim under test, then applied on the forward pass, where the judge sees it.
- Two blindnesses, never conflated: evidence-facing (J3's base excludes the candidate's citation chain) and verdict-facing (no verdict seat sees another's output; only J5 does).

### Step 6: Audit

J5 runs last, over the verdict seats' prompts and records **and** the composer's artifacts: characterization, composed definitions and anchors, disclosures (masking edits, digest curation, non-spawn rationales), pre-registrations.

- First-class targets: the composer's packaging (leakage, steering, filing direction, curation tilt) and the characterization, read for the **salience leak**.
- Report as `empty_objection` any seat drawback unpaid or disproportionate to the position actually taken. `verdict_filter.py` (Step 7) demotes the mechanical cases; J5 reports what the filter cannot see, disproportion included.
- Demonstrate non-spawn rationales: show "untestable as composed" against the pool's contents, never by the party whose filing caused the unreachability.
- Bias is conserved under correction: audit the residuals' direction, not just their size (failure mode 5).

### Step 7: Compose and dispose

Filter first: [`scripts/verdict_filter.py`](scripts/verdict_filter.py) `--pool <evidence>` checks each quote at the place its address names, and turns unpaid, unfound, misplaced or immaterial drawbacks into notes. The builder settles each potential defect: fix it, or confirm the reading.

Then compose by the gates: registered judges only; J5 output in composition input refuses; a verdict from an excluded or inapplicable judge refuses (an inapplicable judge only jurisdiction-abstains); zero surviving verdicts is a typed refusal (selection failure, not opinion).

Dispose per item:

- **promote** / **promote-refined** / **promote-weakened**: dependency notes and audit caveats always carried.
- **merit-refuse**: value-mode merit refuses on all-jurisdiction-abstain. The panel records the user's values as grounded declarations, never ratifies them, and surfaces keystone values (load-bearing for other items' coherence) to whoever gates.
- **abstain-disclosed**: an abstention the design guarantees is disclosed as "untestable as composed," never neutral silence.
- **remand**: misquote-family grounding drawbacks indict the filing, not the claimant. Refile and re-judge; a remand interpreted-around is a paraphrased verdict.
- **thesis-with-falsifier**: universality claims promote carrying their standing counterexample challenge; their corroboration is failed counterexamples, honestly attempted.
- **Construal forks** (two isolated judges resolving one ambiguity oppositely) compose like overlaps: a typed fork, never a silent blend.

## Failure modes: watch yourself

Nine, each bought by a real run and stated in full in [`references/failure-modes.md`](references/failure-modes.md): filing inflation, the most damaging because it feels like service; steering; tautological calibration; designed silence read as neutrality; the friendlier vector; the unauditable layer; the salience leak; the censored dimension; and the fluent key.

## Range

One skeleton composed water-chemistry, comedy, and methodology judges in consecutive hands, carrying no judge, taxonomy, or anchor between them. When the context surprises you, compose new judges into the seats.
