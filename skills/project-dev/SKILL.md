---
name: project-dev
description: "Run a project through four judged stages: mapping its sources, setting up its docs, building, then benchmarks or deployment. Each stage closes with one judge panel and one fix round. Use when the user asks for project-dev, a staged or judged build, a theory-to-code build, a source map before docs, a code panel before benchmarks, or a results audit after them; or when a project's MILESTONES.md carries stage-panel boxes. Companion to project-docs, which keeps the documents."
---

# Project development in four judged stages

This skill runs a project from its sources to its results. `project-docs` keeps the documents and their roles; this skill decides when each stage is done and how a stage is judged. Read the `project-docs` skill first. Its `MILESTONES.md` rule (the pre-registered set, ⬜ expected, ✅ only for built and checked work with evidence) is the ledger this skill writes to. It is not restated here.

## Why the stages and the judges exist

Present-day models, Claude included, have a known behavior: under pressure to finish, a model can drift from the decided design without saying so, drop a feature and explain the gap away, or let a benchmark show what was hoped instead of what was built. The judges guard against that behavior. They are a check on a pattern, not an accusation against the agent doing the work.

The guard has to stay out of the work's way. A gate that blocks running code, or a panel after every edit, makes the work impossible and calls that safety. That is the same failure in another form. So the design is "ironclad, not foolproof": few gates, each one hard to fool, none that stops the builder from working.

## Design rules

Every later section serves these.

- **One panel per stage, one fix round.** Four panels in a project's life, not one per edit. After the fix round the stage closes.
- **Running code is never denied.** Any agent can run and smoke-test code it edits, at any stage. A hook may remind or route to the stage's panel. It never blocks a run. Numbers from a run before its stage closes are debugging output, not results.
- **Progressive.** Each panel judges its stage against the original sources and the closed artifacts of the stages before it. Later stages build on earlier ones; they do not re-try them.
- **Non-regressive.** A closed stage stays closed. A later panel does not reopen an earlier panel. If a later panel shows an earlier artifact misreads a source on a point its own stage depends on, the fix goes in the current fix round, shown with bytes, and is recorded there.
- **No moving goalposts.** Each panel's decision rule is pre-registered before any seat prompt exists, and it is not changed after the candidate is released. A requirement that arises later is added to `MILESTONES.md` as a new dated ⬜, per project-docs. It is never applied backward to a closed stage.
- **Fixes are checked by work, not by another panel.** A fix is verified by its source bytes, a recomputation or a test. A second panel on the same stage runs only if a fix changes a result.
- **Every seat holds the evidence-first standard** (below). Every panel keeps its audit seat and a coverage check.

## The four stages

Each stage maps to one group in `MILESTONES.md` and writes the documents below, in the roles project-docs gives them.

| Stage | MILESTONES group | Writes | Closes with |
| --- | --- | --- | --- |
| 1. Map | Map | the source map and diff, linked from `AGENTS.md` | the map panel |
| 2. Docs | Docs | `AGENTS.md`, `SPEC.md`, `MILESTONES.md`, `DIRECTION.md` | the doc panel |
| 3. Build | Build | code, `SPEC.md` updates, the build check record | the code panel |
| 4. Test | Test | the pre-registration, run outputs, then `README.md` from ✅ milestones | the results panel |

Every stage replaces `DIRECTION.md`'s Latest handoff when its session ends. Closing a stage is a session worth `upsum`: the panel outcome and its fixes go in the record entry, and the evidence paths go beside the milestone.

`MILESTONES.md` holds two kinds of box. A work box (a feature or deliverable) turns ✅ on the builder's own check, with its evidence beside it: tests, a check record. A panel box turns ✅ only when that panel's pre-registered rule passes, and only the panel box closes a stage. All four panel boxes are written as ⬜ at docs setup, so the gates are part of the pre-registered set. The map panel box is ✅ at that point only if the map panel has already run; otherwise it stays ⬜ until the panel that judges the map passes.

### Stage 1: Map, before docs

- **Work.** Map the sources the project rests on: what each says, how the project's objects correspond to them, and a diff where one source revises another. Each mapping line carries a status: derived from the cited text, decided by the project owner (dated), an engineering choice, or a reading (an identification not in the text, stated as such).
- **Candidate.** The map and its diff.
- **Panel reads.** The sources themselves.
- **Question.** Does the map fit its sources? Grounding: do the cited bytes say what the map says? Coherence: does the map hold together? Corroboration: are the identifications right, judged independently of the map's own citation chain?
- **Fix round.** A misreading of a load-bearing source line means the map is rewritten, not patched. The rewrite is the fix round. It is not re-paneled; the stage 2 panel reads the same sources, so remaining drift surfaces there.

### Stage 2: Docs

- **Work.** Write `SPEC.md`, `MILESTONES.md` (pre-registered, with all four panel boxes) and `DIRECTION.md` from the closed map, under project-docs.
- **Candidate.** The three documents.
- **Panel reads.** The map, the diff, and the sources.
- **Question.** Do the docs carry the map faithfully? Look for drift: a status label upgraded or dropped, a citation that no longer says what the doc says, a decided item changed, a symbol renamed.

### Stage 3: Build

- **Work.** Build to `SPEC.md` with no judges. Run, test and smoke-test freely. When the build is done, the builder checks the code against `SPEC.md` line by line and lists each item as built, built differently (with where SPEC now records it), or not built. Gaps in a decided item go to the project owner before any result-bearing run.
- **Candidate.** The code at a recorded commit or tree hash, and the builder's check record.
- **Panel reads.** The code, `SPEC.md`, the map, the sources.
- **Question.** Is the code what the sources and the stage 1 and 2 artifacts say it should be? This panel runs before any result-bearing benchmark or any deployment, so results come from checked code.

### Stage 4: Test (benchmarks or deployment)

- **Before the runs.** Write the pre-registration: predictions, the decision rule, the run settings, what is construction rather than result, and the design-to-code checklist from stage 3. Keep it outside every judge-readable path.
- **Work.** Run the benchmarks on the checked code, or deploy it.
- **Candidate.** The work front to back: code at the run's commit, run logs, outputs, and the claimed results.
- **Panel reads.** Everything above. The audit seat also reads the pre-registration once the other seats have returned.
- **Question.** Do the benchmarks test what they are meant to show? Look for leakage between train and test, metric or baseline gaming, settings that differ from the pre-registration, code that differs from the stage 3 commit, and numbers that do not match the logs.
- **When.** After the runs and before any number enters a record, a README, a manuscript or a handoff. For deployment, before the release is called done.

## The panel standard

Compose every panel with the `judge-composition` skill. Its protocol (filing, blind characterizer, blind composer, anchors gated before release, pre-registration, clean contexts, audit, disposition) is the method and is cited, not repeated. What this skill adds:

### Evidence-first standard, in every seat

Every seat's orientation carries this block, adapted to its seat but not weakened. It turns an evidence-first review rule into a standard of proof. It is not a lean toward clean verdicts: a defect shown in bytes is reported in full.

```text
A drawback names what it rests on, in the evidence the frame counts: source bytes (address and quoted span), a computation (inputs, steps, result, and the file it ran from), or, for a quality the frame defines, the quoted passage and the rule it breaks.
"This cannot be verified" about what the frame defines is not by itself a drawback or an abstain reason: uncertainty serves precision, not default denial.
A doubt you cannot check against the pool or your channels is not a drawback. Return abstain with abstainReason evidence, and state what would settle it.
A limitation counts only if it bears on the same claim the item makes, at the item's stated scope. Uncertainty about a neighboring claim does not refute the item.
Judge the item's strongest supported reading, not a weaker substitute for it.
Two quoted spans that conflict, or a computation that fails, are a potential defect even where a reading reconciles them: return drawback with `potential` set to that reading, never abstain.
A drawback states what it changes: a result, a decided item, or a number. One that changes none is a nitpick: record it as a note, not a drawback. Whether it changes one is shown, not assumed.
```

### Audit seat and coverage check, in every panel

- The audit seat (J5 in judge-composition) is never dropped to save cost. It is the seat that finds what no other seat covered.
- Before release, the composer lists the item cut against the stage's sources: which source sections, which candidate sections, which claims became items. The audit seat reads that list and reports coverage gaps.
- Uncovered parts are written under the stage's ✅ in `MILESTONES.md` ("Not covered: ..."). The next stage's panel covers them by taking them as items, never by being told what to expect.

### Isolation

judge-composition's clean-context rules apply as written (anchors gated before release, pre-registration where no prompt can see it, ground-only briefs, masked authorship). This skill adds:

- Run every seat, the characterizer and the composer headless with judge-composition's `scripts/seat_run.py` (§ *Substrate: headless seats*), each in a masked working copy outside the project, with `--project-root` set to the project. Use `--mode compute` only for a seat that must compute, with exact `--allow` commands, and disclose it. In-session subagents remain a fallback; they inherit instruction files from folders they read, so a panel that uses them says so.
- Probe one seat's context per session before the panel (`run/PROBE.md`), through the same runner.
- The runner saves the exact prompt bytes and each seat's tool log; `run.json` `outside_paths` is the access check (`run/access_check.md` summarises it).
- Before the fix round, run judge-composition's `scripts/verdict_filter.py` over each seat's verdicts with `--pool`, and with `--require-rests-on` for panels composed under judge-composition 0.5.12 or later. Only drawbacks that are paid for and material, with no quote shown to be away from the place it cites, enter the fix round; the demoted ones are listed in `OUTCOME.md` as notes with their reasons.
- Disclose residual contamination in the outcome record, with its direction.

### Fix round and disposition

- The builder makes one round of fixes. Each fix in `run/OUTCOME.md` cites the bytes or the computation that shows it right. Keep pre-fix copies in `run/_pre_fix_<date>/`.
- A drawback the builder judges to be a seat error is answered with the bytes that settle it. If the bytes do not settle it, it stays open.
- A fix that would change a decided item, or a settled result or printed number, goes to the project owner as an exception before it is applied. The box waits for that one item; independent work continues.
- Apply the pre-registered rule. Check the box only if it passes, with the outcome path and the "Not covered" line in the same edit.

## Stage record layout

One folder per stage under the project's runs root:

```text
{Stage_Folder}/
  PREREG_{Date}.md          held outside seat paths until seats return
  composition/              characterization, seats, anchors, anchor key, composer report, item cut
  seat/                     the exact seat definitions as released
  sources/                  masked copies the seats read
  run/
    PROBE.md
    GATE_RECORD.md
    {Seat}_verdicts.md
    {Audit_Seat}_audit.md
    OUTCOME.md              rule applied, fixes with their evidence, not-covered list, disclosures
    access_check.md
    prompts/                exact bytes
    _pre_fix_{Date}/
```

Suggested stage folder names: `map-panel/`, `doc-audit/`, `code-audit/`, `results-audit/`.

## Proportion

The stages fit the project. A project with no external sources has a one-page stage 1 (what it rests on, and that there is nothing to diff), judged in the stage 2 panel instead of its own. A small tool may fold stages 3 and 4 into one panel after its tests run. A folded panel still leaves each stage group ending in its own panel box; the box names the shared panel, and both boxes turn ✅ together. Say which stages apply in `DIRECTION.md` when the docs are set up, and keep to it. Do not add a panel to cover for not checking one's own work; if a fix needs a judge to find its bugs, the fix was not done.

## Hooks

The Lexideck Dovetail plugin ships two reminder hooks for this skill: one before a run that writes results, one after an edit to `MILESTONES.md`. They act only in a project with a `project-dev.json` beside its docs (format in the repository at `hooks/project_dev_hooks.py`; design at `docs/project-dev/hooks-design.md`). They never deny a tool call, never set a permission decision, and fail open. Installed as a bare skill directory, without the plugin, this skill has no hooks.

## Report

Report as project-docs asks, and add: the stage, the panel record path, whether the pre-registered rule passed, each fix with its evidence, what was not covered, and any exception sent to the project owner. Bring the project owner only questions that are theirs (theory, decided items, exceptions), one at a time. Do not call a stage closed whose box is still ⬜.

## Lineage

Designed by Matthew Murphy (Lexideck Technologies), written with Claude, December 2026. First run end to end on a small practice study (summary in the repository at `docs/evidence-first/STUDY.md`), whose results a judge panel audited before they were reported.
