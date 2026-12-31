---
name: project-dev
description: "Run a project through four judged stages: mapping its sources, setting up its docs, building, then benchmarks or deployment. Each stage closes with one judge panel and one fix round. Use when the user asks for project-dev, a staged or judged build, a theory-to-code build, a source map before docs, a code panel before benchmarks, or a results audit after them; or when a project's MILESTONES.md carries stage-panel boxes. Companion to project-docs, which keeps the documents."
---

# Project development in four judged stages

Runs a project from sources to results. project-docs keeps the documents and roles; this skill sets when each stage closes and how it is judged. Read project-docs first. Its MILESTONES.md rule (pre-registered set, ⬜ expected, ✅ only for built and checked work with evidence) is the ledger this skill writes to.

## Design rules

- One panel per stage, one fix round. Four panels total, not one per edit. After the fix round the stage closes.
- Running code is never denied. Agents may run and smoke-test code at any stage. A hook may remind or route to a panel; it never blocks a run. Pre-close run numbers are debugging output, not results.
- Progressive. Each panel judges its stage against the original sources and prior closed artifacts. Later stages build on earlier ones without re-trying them.
- Non-regressive. Closed stages stay closed. If a later panel shows an earlier artifact misread a source point its own stage depends on, repair it in the current fix round with byte evidence and record it there.
- No moving goalposts. Pre-register each panel's decision rule before any seat prompt exists; do not alter it after candidate release. Later requirements become new dated ⬜ lines in MILESTONES.md, never backward rules on closed stages.
- Fixes are checked by work, not by a second panel: verify with source bytes, recomputation, or tests. Re-panel a stage only if a fix changes a result.
- Every seat holds the evidence-first standard below. Every panel keeps its audit seat and a coverage check.

## The four stages

| Stage | MILESTONES group | Writes | Closes with |
| --- | --- | --- | --- |
| 1. Map | Map | source map and diff, linked from AGENTS.md | map panel |
| 2. Docs | Docs | AGENTS.md, SPEC.md, MILESTONES.md, DIRECTION.md | doc panel |
| 3. Build | Build | code, SPEC.md updates, build check record | code panel |
| 4. Test | Test | pre-registration, run outputs, README.md from ✅ milestones | results panel |

At each stage session end, replace DIRECTION.md Latest handoff. At stage close, run upsum: panel outcome and fixes go in the record entry; evidence paths sit beside the milestone.

MILESTONES.md holds two box types. Work boxes (features or deliverables) turn ✅ on the builder's own check with evidence (tests, check record). Panel boxes turn ✅ only when that panel's pre-registered rule passes, with `run/OUTCOME.md` beside it; only the panel box closes a stage. Write all four panel boxes at docs setup as the last line of each stage group, as ⬜ (except a map panel box that already passed its rule). A failed and rewritten map stays ⬜ until stage 2 passes, then names that panel.

### Stage 1: Map, before docs

- Work: map base sources (what each says, object correspondence, diff where one revises another). Tag each line: derived from cited text, decided by project owner (dated), engineering choice, or reading (identification not in the text, stated as such).
- Candidate: map and diff.
- Panel reads: the sources themselves.
- Question: does the map fit its sources? Grounding (cited bytes match), coherence (holds together), corroboration (identifications right independently of the map's citation chain).
- Fix round: a misread load-bearing line means rewriting the map, not patching. The rewrite is the fix round; stage 2 reads the same sources, so remaining drift surfaces there.

### Stage 2: Docs

- Work: write SPEC.md, MILESTONES.md (pre-registered, all four panel boxes), and DIRECTION.md from the closed map under project-docs.
- Candidate: the three documents.
- Panel reads: map, diff, and sources.
- Question: do the docs carry the map faithfully? Check status-label upgrades or drops, citations no longer matching, changed decided items, renamed symbols.

### Stage 3: Build

- Work: build to SPEC.md with no judges; run and smoke-test freely. When done, check code against SPEC.md line by line and mark each item built, built differently (with where SPEC records it), or not built. Bring gaps in decided items to the project owner before any result-bearing run.
- Boundary-test rule (anti-mock-deception): keep isolated unit tests strictly for pure logic, parsers, security denies, error injection, and structural invariant locks; never use mocks to certify a seam is wired. Before turning a wired module box ✅ or closing Stage 3, verify a mock-free live boundary round-trip through the real caller/schema/server path (forbidding 400..500 responses, unwired advertised tools, and schema-vs-runtime mismatches), inspect real-data artifacts when operating on a real corpus or cache, and sweep any forbidden constraint (such as no killing timers or silent truncations) repo-wide with a structural test.
- Candidate: code at a recorded commit or tree hash, plus the builder's check record.
- Panel reads: code, SPEC.md, map, sources.
- Question: does the code match the sources and closed stage 1 and 2 artifacts? Run before any result-bearing benchmark or deployment.

### Stage 4: Test (benchmarks or deployment)

- Before runs: write the pre-registration (predictions, decision rule, run settings, construction vs result, stage 3 design-to-code checklist) outside every judge-readable path.
- Work: run benchmarks on checked code, or deploy.
- Evaluation hygiene: use exact matching only where exactness is ground truth (exact numbers, absent-term checks, security denies); evaluate open-ended summaries, essays, and docs on real grounding, zero fabrication, and link integrity rather than rigid secret-substring rubrics or hardcoded doc-count locks.
- Candidate: code at the run commit, run logs, outputs, claimed results.
- Panel reads: everything above. The audit seat reads the pre-registration only after other seats return.
- Question: do benchmarks test what they claim? Check train/test leakage, metric or baseline gaming, settings drift from pre-registration, code drift from stage 3 commit, and numbers mismatching logs.
- When: after runs and before any number enters a record, README, manuscript, or handoff; for deployment, before declaring release done.

## The panel standard

Compose panels with judge-composition (filing, blind characterizer, blind composer, gated anchors, pre-registration, clean contexts, audit, disposition). This skill adds:

### Evidence-first standard, in every seat

Paste word for word into every seat orientation before seat-specific lines. This is a standard of proof, not a lean toward clean verdicts: report byte-evidenced defects in full.

```text
A drawback names what it rests on, in the evidence the frame counts: source bytes (address and quoted span), a computation (inputs, steps, result, and the file it ran from), or, for a quality the frame defines, the quoted passage and the rule it breaks.
"This cannot be verified" about what the frame defines is not by itself a drawback or an abstain reason: uncertainty serves precision, not default denial.
A doubt you cannot check against the pool or your channels is not a drawback. Return abstain with abstainReason evidence, and state what would settle it.
A limitation counts only if it bears on the same claim the item makes, at the item's stated scope. Uncertainty about a neighboring claim does not refute the item.
Judge the item's strongest supported reading, not a weaker substitute for it.
Two quoted spans that conflict, or a computation that fails, are a potential defect even where a reading reconciles them: return drawback with `potential` set to that reading, never abstain.
A drawback states what it changes: a result, a decided item, or a number. One that changes none is a nitpick: record it as a note, not a drawback. Whether it changes one is shown, not assumed.
```

### Audit seat and coverage check

- Never drop the audit seat to save cost; it catches what other seats miss.
- Before release, the composer lists the item cut against stage sources (which source sections, candidate sections, and claims became items). The audit seat checks it for coverage gaps.
- Record uncovered parts under the stage ✅ in MILESTONES.md as "Not covered: ...". The next stage's panel takes them as items without telling it what to expect. Results panels have no next stage: uncovered items stay on that line and are never reported as checked.

### Isolation

Follow judge-composition's clean-context rules (gated anchors, inaccessible pre-registration, ground-only briefs, masked authorship). Additionally:

- Run seats, characterizer, and composer headless via `scripts/seat_run.py` in a masked working copy outside the project with `--project-root`. Use `--mode compute` only when a seat must compute, with exact `--allow` commands, and disclose it. Fallback in-session subagents inherit folder instruction files; disclose that if used.
- Probe one seat's context per session before the panel (`run/PROBE.md`) via the same runner.
- The runner records exact prompt bytes and tool logs; `run.json` outside_paths checks access (summarized in `run/access_check.md`).
- Before the fix round, run `scripts/verdict_filter.py` over seat verdicts with `--pool`, and with `--require-rests-on` for panels composed under judge-composition 0.5.12 or later. Only paid-for, material drawbacks with verified quote locations enter the fix round; list demoted ones as notes with reasons in OUTCOME.md.
- Disclose residual contamination and its direction in OUTCOME.md.

### Fix round and disposition

- One fix round by the builder. In `run/OUTCOME.md`, cite bytes or computation proving each fix. Keep pre-fix copies in `run/_pre_fix_<date>/`.
- Answer a claimed seat error with settling bytes; if bytes do not settle it, it stays open.
- Fixes changing a decided item, settled result, or printed number go to the project owner as an exception before applying. Only that box waits; independent work proceeds.
- Apply the pre-registered rule. Check the box only if it passes, adding the outcome path and Not covered line in the same edit.

## Stage record layout

One folder per stage under the runs root (suggested: map-panel/, doc-audit/, code-audit/, results-audit/):

```text
{Stage_Folder}/
  PREREG_{Date}.md          held outside seat paths until seats return
  composition/              characterization, seats, anchors, anchor key, composer report, item cut
  seat/                     exact seat definitions as released
  sources/                  masked copies seats read
  run/
    PROBE.md
    GATE_RECORD.md
    {Seat}_verdicts.md
    {Audit_Seat}_audit.md
    OUTCOME.md              rule applied, fixes with evidence, not-covered list, disclosures
    access_check.md
    prompts/                exact bytes
    _pre_fix_{Date}/
```

## Proportion

Fit stages to the project. With no external sources, write a one-page stage 1 (what it rests on, nothing to diff) judged in stage 2. Small tools may fold stages 3 and 4 into one panel after tests run; each stage group still ends in its own panel box naming the shared panel, turning ✅ together. State which stages apply in DIRECTION.md at docs setup. Do not add a panel to substitute for checking your own work.

## Hooks

The Lexideck Dovetail plugin ships two reminder hooks (pre-run when writing results; post-edit on MILESTONES.md), active only beside a `project-dev.json` (`hooks/project_dev_hooks.py`; `docs/project-dev/hooks-design.md`). They never deny tool calls, never set permission decisions, and fail open. Bare skill installs have no hooks.

## Report

Report per project-docs, adding: stage, panel record path, pre-registered rule outcome, each fix with evidence, uncovered items, and any exception sent to the project owner. Bring the owner only owner questions (theory, decided items, exceptions), one at a time. Never call a stage closed while its box is ⬜. Report pure unit checks, mock-free live boundary checks, and real-data runs separately rather than one blended green count.
