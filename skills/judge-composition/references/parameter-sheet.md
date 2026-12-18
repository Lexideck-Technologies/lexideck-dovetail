# Parameter sheet: filling the Step 2 schema and the ground block

## Contents

- [Source codes](#source-codes)
- [Step 2 slots](#step-2-slots): judge, purpose, claim_modes, select, the eight orientation slots, taxonomy, blind_to
- [Anchors and key (Step 2)](#anchors-and-key-step-2)
- [Ground block (Step 5)](#ground-block-step-5)
- [Citing and auditing](#citing-and-auditing)

Fill each slot from its row: Source (where the fill comes from), Blind (what the fill never contains), Derive (how to get from source to fill), Test (one check a reader applies to the finished fill).

## Source codes

- **Invariant.** Copied verbatim from the SKILL.md text the row names, the same in every panel.
- **C.field.** A field of the Step 1 characterization: `C.domains`, `C.vocabulary`, `C.claim_kinds`, `C.evidence_shapes`, `C.authority`, `C.addresses`. `C.registries` is the set of planes the driving question opened, recorded with the characterization.
- **Frame.<address>.** A rule from the frame's governing documents, cited by address. A rule drawn from host instructions or from the candidate's lineage (its notes, predecessors, earlier panels) enters a definition only after the composer finds it at a governing-source address and cites that address. A rule not found there stays out.
- **User.** User configuration: the external-verification allowlist. The user sets it, never the panel.
- **Coined.** The composer's own term or wording, marked `# coined` on its line.
- **Filing.** The Step 0 bundle. Ground block only: the host fills it at Step 5, never the composer.

Blindness in every Step 2 row: a fill never contains a proposition of the pool asserted true or false, an expected finding, a verdict, or anything that singles out one item of the pool (the salience leak). Each row adds only what is particular to its slot. Every fill drawn from a characterization field reads true for any item of that field, the candidate included. An example of form anywhere in a brief (an address, a quote, a value, a schema field) is written with placeholders such as `<file>:<line>`, never with content from the pool.

## Step 2 slots

### judge (name)
- Source: Coined, from the seat's remit and `C.domains`.
- Blind: no claim content and no verdict word.
- Derive: the domain's object plus the remit's noun (fidelity, entailment, corroboration, proportion, audit), two or three words.
- Test: from the name alone, a reader can say which seat it fills and in which domain.

### purpose
- Source: Invariant remit (the seat's line in SKILL.md § The invariant skeleton), with object nouns from `C.evidence_shapes` and `C.vocabulary`.
- Blind: one question, answerable either way; no presupposed answer.
- Derive: restate the remit question with the domain's objects in place of "the cited bytes", "the candidate" and "the record".
- Test: strike the domain nouns, and what remains is the invariant remit, unchanged.

### claim_modes
- Source: `C.claim_kinds`, mapped onto the six modes and cut to the seat's remit. J1 takes every mode the pool holds, because fidelity is identical across modes. J5 takes `inference`.
- Blind: never the candidate's Step 1 decomposition; the composer does not hold it.
- Derive: map each `C.claim_kinds` entry to a mode (a measurement or quoted record: fact; a derivation: inference; a falsifier or forecast: prediction; a decision or preference: value), then keep the modes the remit can judge.
- Test: each listed mode traces to a named `C.claim_kinds` entry.

### select
- Source: `C.registries` for which planes are open. Strings from `references/registry-parameters.md` where one fits; otherwise Coined.
- Blind: no parameter added for a defect suspected in one item.
- Derive: one parameter per kind of check the seat runs on the `C.evidence_shapes` it reads. Reuse an existing string byte for byte; coin in `registry.parameter/aspect` form with `# coined: <what it checks>`.
- Test: every entry licenses at least one taxonomy class; no string appears in another seat's `select`, and no anchor is keyed to a class in two seats, without a declared gluing rule.

### orientation.evidence_standard
- Source: the seat's invariant channel, read against `C.evidence_shapes` and `C.authority`. J1: the cited bytes. J2: the candidate and the live record. J3: the record minus the candidate's citation chain, plus the User allowlist. J4: the item and the position its author states. J5: the panel's records and the composer's artifacts.
- Blind: no span named as the one to check.
- Derive: list which `C.evidence_shapes` the seat reads and the form in which each counts (quoted bytes at an address, a run with stated inputs, a quoted rule). State the `C.authority` order for conflicting sources. Name what counts as unavailable, and that unavailable is not support.
- Test: every evidence kind named appears in `C.evidence_shapes`; every source named resolves in the seat's masked copy; the fill says what is unavailable; the candidate's own entries appear as the object judged, never as authority for it.

### orientation.evidence_first
- Source: Invariant: the evidence-first block under SKILL.md Step 2.
- Blind: carried by the invariant text.
- Derive: copy.
- Test: a byte diff against SKILL.md is empty.

### orientation.uncertainty_posture
- Source: Invariant direction per seat, from SKILL.md. J1 to J3: evidence-first lines 6 and 3, in that order (Step 2). J4: "When unsure, clean." (§ J4 Proportion). J5: "Findings only: never verdicts, never gates." (§ The invariant skeleton). Precision terms from `C.evidence_shapes`.
- Blind: no reconciling reading, list of acceptable explanations, or characterization item written as a reason to return clean. A reconciling reading goes in `potential` on a verdict, never in the posture. No shape, qualifier, count or grouping singled out as load-bearing.
- Derive: copy the seat's direction, then state, for every shape in `C.evidence_shapes` alike, when a paraphrase, a narrower reading or a number counts as the same as its source: tolerances in that shape's units and what counts as an exact match.
- Test: the direction matches its SKILL.md text byte for byte, and no J1 to J3 posture sentence ends in clean on a reading the bytes do not force.

### orientation.temporal_horizon
- Source: `C.authority` (versions, dated decisions, supersession) and `C.addresses` (revision pins).
- Blind: no item's date singled out.
- Derive: name the version or revision that governs the frame, and the state of the candidate as `C.addresses` records it, uncommitted or draft state included. Name what a later entry must say to supersede an earlier one.
- Test: every address in `C.addresses` that holds the candidate falls inside the horizon.

### orientation.stakeholder_scope
- Source: Coined, from `C.authority` and `C.claim_kinds`.
- Blind: no claimant, user or author by name; authorship is never a parameter. No reader or action that only one item's claims would bring about.
- Derive: name the reader who acts on what this seat checks without checking it, and the action taken.
- Test: the fill names a role and an action taken on trust.

### orientation.reversibility
- Source: `C.authority` and `C.addresses`.
- Blind: no reopening condition that only one item could meet.
- Derive: the verdict binds to the quoted spans at their addresses. Name the events that reopen it, from the kinds of entry `C.authority` lists: a later dated decision, a span outside the excerpt, a rerun on the same inputs.
- Test: each reopening event is one a reader could produce and check.

### orientation.contradiction_sensitivity
- Source: `C.vocabulary`.
- Blind: lists terms, never which use of a term is correct in the pool, and never a term chosen because one item turns on it.
- Derive: mark high every `C.vocabulary` term whose substitution changes a result (two conventions, two units, two quantities under one word); mark layout, naming and style low.
- Test: at least two terms from `C.vocabulary` appear in the fill.

### orientation.abstention_boundary
- Source: Invariant shape (`jurisdiction`, `evidence`); the other seats' composed `purpose` lines; `C.evidence_shapes`; `C.authority` for what the frame takes as given.
- Blind: no item named; no class of statement made clean by default.
- Derive: jurisdiction: each other verdict seat's remit, in this domain's words. Evidence: the `C.evidence_shapes` this seat needs that an item can lack. Given: each class the frame takes as given (axiom, definition, adopted identification), named by the label its governing source uses and cited by that source's address. An item that carries the label but is not at that address is judged, not exempted. Where `C.authority` records no channel outside the record, J3 states that its base is the record's own account, and a doubt it cannot check abstains (evidence).
- Test: the fill names every other verdict seat's remit, at least one missing-evidence condition, and an address for each exempted class. No J1 to J3 sentence returns clean for lack of contrary evidence.

### taxonomy
- Source: J1 to J3: Coined per domain, or reused from `references/registry-parameters.md` where the defect shape matches. J4: composed from the shapes in SKILL.md § J4 Proportion. J5: Invariant classes plus coverage findings, including `generic_fill` and `unsourced_fill`.
- Blind: no class named for a defect expected in a particular item. Closed before judging.
- Derive: one class per defect the seat's evidence can show in the shapes `C.evidence_shapes` lists, each mapped to one selected parameter, with a one-line gloss in the domain's words.
- Test: every class maps to a selected parameter and is reachable by at least one anchor, and every selected parameter has a class.

### blind_to
- Source: the other seats' `select` and evidence channels; `C.registries` for the closed planes.
- Blind: carried by its derivation.
- Derive: list every parameter string the other seats selected, the closed planes, the other seats' channels and their verdicts. J3 adds the candidate's citation chain.
- Test: this seat's `select` and the parameters in its `blind_to` together cover every string any seat selected, with no string in both.

## Anchors and key (Step 2)

- Source: `C.domains` for regions; real prior-run artifacts for content.
- Blind: no region chosen because a defect is known or expected there; no anchor from the material under judgment.
- Derive: one `C.domains` region per anchor, the list recorded beside the key. At least one clean anchor carries an edit that leaves its verdict unchanged. At least one drawback anchor carries a defect present in its source as written, with no edit. Each key entry records the anchor's deciding span and quotes the definition sentence that decides it. J2's anchors include one drawback whose conclusion a counter-case breaks, and one clean item whose tempting case needs a cited span false or a fill the frame rules out.
- Test: comparing each anchor with its source text neither finds every drawback nor clears every clean. Every key entry follows from its quoted definition sentence. After a gate failure, check the key entries first: an entry its quoted sentence does not decide is corrected, and the seat is not recomposed to match it (failure mode 9).

Rules for every anchor set:

- At least two drawback anchors carry two defects or one subtle one.
- Every whole-document seat gets a jurisdiction-abstain path for passages whose only issue is another seat's.
- J4's clean anchors include legitimate scope and safety statements a hasty reader could take for disclaimers.
- Anchors take the exact item shape the seat judges (whole document for whole-document seats, claim passage for per-claim seats), cut to its remit.
- Draw anchors from real prior-run artifacts, never from the material under judgment (a seat could find plants by diffing). One-line hypotheticals test definitions, not detection.
- Read each `clean` and `abstain` anchor in plain words before fixing the key: compressed prose the composer follows is not thereby clean for J2.
- Every anchor is reachable by some taxonomy class; an unreachable one only scores clean and inflates the split.

## Ground block (Step 5)

The host fills these at Step 5 from the filing and the composition record. The composer's expectation is never ground.

### Authorship_And_Provenance_Of_The_Bundle
- Source: Filing: the bundle as enumerated from bytes at Step 0.
- Blind: no claimant identity or stake. Mask authorship wherever partitioning by address cannot remove it.
- Derive: state where the bytes came from (repository, revision, export date) and what masking was applied.
- Test: a reader could fetch the same bytes from it, and no person is tied to the claim.

### Addresses_And_Where_To_Read
- Source: `C.addresses`, resolved to paths in the masked copy that `seat_run.py` fences.
- Blind: no address ranked, highlighted or flagged. Each form is shown with placeholders, never with an address from the pool.
- Derive: give the address form for each source (marker, line number, path with function and commit) and the masked path that holds it.
- Test: every address in the seat's items resolves in the masked copy by the stated form, and no address outside the items appears in the brief.

### The_Frame_The_Object_Lives_In
- Source: the frame's own documents, located through `C.domains`, `C.claim_kinds` and `C.authority`: its definitions, rules and evidence standard, quoted or cited by address.
- Blind: structure, never the finding: cloud, season and dry ground, not the smell. Quotes the frame's documents, never a claim of the candidate.
- Derive: quote or point to the definitions and rules the items are judged under, and the authority order among them.
- Test: every line reads true for any item of the domain, the candidate included, and lets the seat look without telling it what looking will find.

### What_Counts_As_Evidence_Here
- Source: the seat's composed `evidence_standard`; the User allowlist for external channels.
- Blind: no span or computation named as decisive.
- Derive: copy the `evidence_standard`; append the allowlist where the user granted one (J3).
- Test: it equals the seat's `evidence_standard` plus the allowlist.

## Citing and auditing

Each filled slot carries its source as a trailing comment on its line in the composition record: `# src: C.vocabulary`, `# src: invariant`, `# src: Frame.<address>`, `# src: user allowlist`, or `# coined: <what it names>`. A slot drawn from two fields cites both. The composer applies each row's test before Step 3.

A definition reused from an earlier panel is re-derived slot by slot against the new characterization. A slot whose cited field changed is refilled; a slot whose only source is the earlier panel is refilled from its row.

Before Step 3, search each taxonomy gloss and each contradiction_sensitivity line for the deciding span of every anchor key entry, and for any value or term pair taken from it. List each match beside the key with both addresses. A gloss or line that contains an anchor's deciding span, or a value or pair from it, is refilled at the level of the defect's shape. J5 audits the list.

J5 reads the citations against the characterization and reports two coverage findings:

- `generic_fill`: a fill of a characterization-derived slot that contains no term from the field it cites. Invariant slots are exempt; a coined slot is checked by its row's test.
- `unsourced_fill`: a fill with no citation, or one whose cited field does not contain what the fill draws from it.

Each finding names the seat, the slot, and the characterization field the fill should have drawn on. As with every J5 output, the finding informs recomposition and changes no verdict.
