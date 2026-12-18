# Lexideck Dovetail Release Notes

## v0.5.12 (2026-12-18)

**judge-composition: operating rules in the body, slot rules in references.**
`SKILL.md` had grown past the ~19,900-character prefix that survives
compaction, so Steps 6 and 7 were lost in compacted sessions, and about one
word in six told the history of the instructions. A diagnosis of eleven real
panels found composers filling the Step 2 slots in ways no rule stopped: the
doubt direction filled toward clean in some panels and toward drawback in
others, expected findings written into taxonomies and anchors, frame facts taken
from host rules or the candidate's lineage, anchors a seat could pass by
diffing, and fills copied from earlier panels.

- **The body.** `SKILL.md` is 18,965 characters and holds operating rules only.
  History, provenance, the reasons stated beside rules, the worked runner and
  the worked-run accounts moved to `references/thesis-and-provenance.md` and
  `references/records/README.md`, as did the run accounts in
  `references/failure-modes.md` and `references/substrate-and-cases.md`, so the
  instruction references hold rules only. The licence moved to the
  frontmatter (`license: CC-BY-4.0`). The decision-rule paragraph moved to
  `references/decision-rule-checks.md`; the non-spawn and residual-direction
  rules to `references/failure-modes.md` (modes 4 and 5); the anchor rules to
  `references/parameter-sheet.md` (§ Anchors and key).
- **Records.** The twelve mirrored records, `judge_panel.ts` and the mirror
  README moved to `references/records/`. Their blob SHAs are unchanged.
  `references/records/CONTENTS.md` lists each record's sections by line,
  because a byte-pinned mirror cannot carry its own contents list.
- **Index.** `references/INDEX.md` lists every reference file, instruction files
  first, with the question each answers and when to read it.
- **Parameter sheet.** `references/parameter-sheet.md` gives every Step 2 slot
  and every ground-block slot a source, a blindness rule, a derivation and a
  test. The doubt direction is copied per seat, never composed. Frame rules
  from host instructions or lineage enter only when found at a governing-source
  address. Anchors and keys: at least one clean anchor carries an edit and at
  least one drawback is a natural defect, and each key entry quotes the
  definition sentence that decides it. J5 gains two coverage findings,
  `generic_fill` and `unsourced_fill`. Step 1's characterization adds
  addresses and records the registry planes the driving question opens.
- **J2 counter-case.** `references/counter-case.md`: J2 tests whether named
  premises force a conclusion by keeping every cited span, definition and
  live-record span true and setting what they leave open to the value the
  conclusion excludes. One try per open entry, so the search ends inside the
  frame. Doubt about a premise or a source is not a counter-case.
- **`rests_on`.** A new schema field names the one premise a `clean` or
  `drawback` verdict falls without, with its source; `default` marks a clean
  given by a seat's invariant default. J5 tests it with the counter-case method
  and reports `unforced_reason`: a right verdict reached on a premise its source
  does not force.
- **verdict_filter.py.** Parses and renders `rests_on`. On a drawback, a
  `rests_on` that names no source, or whose source is unpaid, unfound or
  misplaced, demotes it; on a clean, it adds a note and the verdict stands. `--require-rests-on` demotes a
  drawback with no `rests_on`, and project-dev's filter call now passes it.
  Counter-case segments in evidence are not read as citations. The summary adds
  `rests_on_checked`, `rests_on_failed`, `rests_on_missing` and
  `rests_on_default`. The self-test has 154 checks.
- **Salience.** Step 3 opens with a host check: you hold the Step 1 sub-claims, so search every composed fill for their terms, values, quantifiers and qualifiers, and return a matching fill to the composer by seat and slot only. Every fill drawn from a characterization field reads true for any item of that field, and every example of form in a brief uses placeholders. Step 1 again says why the characterization stays descriptive.
- **Held expectation.** Step 5 keeps the expectation out of the seat's prompt and writes it to the run's pre-registration; the collaborator is asked only when the expectation would change what the seat is asked to do. self-play's held-expectation paragraph says the same for players.

**hypershot-protocol and prompt-engineering: bind every variable.**

- hypershot-protocol Rule E: every variable is Supplied (`${...}`), Derived (`{...}`), Improvised (`...` or `{Name}` at the lightest setting that works) or Invariant, and blind slots are named. Checklist item 6 is the fill test: no slot left unfilled except declared free variables.
- prompt-engineering best practice 5: write an acceptance test before the first run; stop when it passes or after three rounds, and report what still diverges.
- prompt-engineering best practice 6, and the Ground blocks of hypershot-protocol, judge-composition and self-play: leave a held expectation out of the agent's prompt and write it to the run's pre-registration, outside every path the agent can read. Ask the collaborator only when the expectation would change what the agent is asked to do, and before installing any standing configuration. No skill cites `spark-steering` for this any more.
- prompt-engineering's `## Lineage` section moves to `CREDITS.md`; departures from the source are recorded in `docs/prompt-engineering/DEVIATIONS.md`.

**Cleanup: skills hold instructions; reasons, history and records move to `docs/`.**

- Root `AGENTS.md` keeps the rules. Reasons, history and measurements move to `docs/repo-history.md`; release, branch-settings, tag-ruleset and supply-chain procedure moves to `docs/release-integrity.md`.
- `docs/self-play/AGENTS.md` and `docs/subagent-composition/AGENTS.md` are renamed `UPSTREAM-AGENTS.md`. The only rule file is the root `AGENTS.md`, apart from the `tiny-tokenizer` eval fixture.
- New `docs/README.md` indexes every file under `docs/`. New `INDEX.md` files in `docs/better-skill-creator/`, `docs/project-dev/`, `docs/upsum/` and `docs/self-play/records/`.
- New `docs/prompt-engineering/EDITING.md` states the six editing invariants for the prompt-engineering skill. `DEVIATIONS.md` keeps the original section as a dated record.
- Long records in `docs/` gain contents lists.
- self-play: the four trellis mirrors move from `skills/self-play/references/` to `docs/self-play/records/`, byte for byte; blob SHAs re-verified. Their provenance and MIT notice are in `docs/self-play/records/INDEX.md` and `docs/self-play/records/LICENSE.md`.
- self-play: `skills/self-play/references/measurement-and-reporting.md` is removed. Its one rule not stated elsewhere, 19(c), is in `skills/self-play/references/measurement-bounds.md`.
- self-play: dated accounts and measurements move from `SKILL.md` to `docs/self-play/records/skill-body-accounts.md`. Lineage moves to the new `CREDITS.md`.
- self-play: a player that must be fully closed runs headless with `judge-composition`'s `scripts/seat_run.py`. The project `CLAUDE.md` audit applies to `Agent`-path players.
- self-play: the `vendor/` pin history moves from `docs/self-play/docs/DEPENDENCIES.md` to `docs/provenance.md`.
- better-skill-creator: history, measured cases and design reasons move from the agent and reference files to `docs/better-skill-creator/DESIGN-RECORD.md`. Lineage moves to the new `CREDITS.md`.
- better-skill-creator: the panel's eight-step running order is stated once, in `skills/better-skill-creator/references/grading-panel.md`.
- better-skill-creator: the manifest template's help text says `statements` and `no-material` exist for `inputs` entries that describe no file (a tool, or the statements themselves).
- project-dev: design reasoning moves to `docs/project-dev/rationale.md`; lineage moves to the new `CREDITS.md`.
- project-dev hook: the removed-milestone reminder treats a line whose old text is a prefix of a new line as kept, so closing a box with its evidence appended no longer reads as a removal, and a line replaced by another still does. Tests cover both.
- project-docs: lineage moves to the new `CREDITS.md`.
- upsum: design reasons and history move to `docs/upsum/design-notes.md`; lineage moves to the new `CREDITS.md`. The failure-modes section is removed as a duplicate of the steps.
- upsum `checks.py`: what a check skips by design (archival folders, non-markdown files, fenced blocks, the remote) is reported as scope and no longer sets exit 1. Only a needed input the check could not read does. A file with no fence is no longer counted as fenced.
- New `scripts/test-upsum-checks.py` tests `checks.py` exit codes 0, 1 and 2; it runs in CI.
- subagent-composition: hook mechanics and the disproving-arm provenance move from `SKILL.md` to the provenance record, which moves from `skills/subagent-composition/references/provenance.md` to `docs/subagent-composition/provenance.md`. The skill no longer ships a `references/` folder; `SKILL.md` links the record by repository URL.
- subagent-composition: the `Agent` call's accepted parameters are stated without a CLI version, and the tool's own schema wins where it lists more. Only the project `CLAUDE.md` leg of the ledger is probed, so a build that depends on another leg plants a canary in it.
- self-play: a gate skill (`prompt-engineering` or `hypershot-protocol`) that does not load after one re-invocation, or is not installed, now stops the run: author no player prompts and report which skill did not load. `SKILL.md`, `docs/self-play/docs/INTERFACE.md`, `DEPENDENCIES.md` and root `AGENTS.md` agree.
- self-play: `DEPENDENCIES.md` and `INTERFACE.md` name four dependencies; a held expectation goes to the run's pre-registration, and `spark-steering` is no longer a dependency. `references/README.md` links `docs/self-play/docs/RUNBOOK.md` by repository URL.
- spark-steering: "Weight against R" asks the model to rule out the other four axes before settling on R; the primitive counts behind it, and the corpus derivation in `references/steer-1-levers.md`, move to `CREDITS.md`.
- better-skill-creator: three measured or historical sentences in `references/grading-panel.md`, `agents/panel/seat-frame.md` and `references/description-optimization.md` are restated as rules; their evidence is in `docs/better-skill-creator/DESIGN-RECORD.md`.
- better-skill-creator: rule changes. A gluing rule that cannot decide now composes to `abstain`/`jurisdiction` (was `evidence`). The comparator stops only on a leak in a path, a file name or a run-record file; a marker inside a file's contents is reported in `reasoning`. The analyzer skips Mode 2 on a `TIE`. The grader accepts `inspection_tools`. Run sub-agents write `transcript.md` and `user_notes.md`.
- project-dev, subagent-composition, spark-steering, upsum: rule changes. The evidence-first block is pasted word for word into every seat, and panel boxes go last in their stage group. The results panel's uncovered items stay on its "Not covered" line and are never reported as checked. The return frame gains a `Stop when` line, and clean-room seats get no prior decisions. A P call that the user can answer within the task is asked in chat. upsum fills Left every time.
- Root `AGENTS.md`: the never-edit-a-mirror rule covers any file whose SHA is recorded beside it, wherever it lives, rather than one folder.
- spark-steering: the un-tool lineage moves from `skills/spark-steering/references/steer-1-levers.md` to `skills/spark-steering/CREDITS.md`.
- Release scripts and `.github/workflows/release-publish.yml`: comments and one failure message now name `docs/release-integrity.md` instead of `AGENTS.md`. The workflow comment records the tag ruleset as live (id 28907179).

## v0.5.11 (2026-12-15)

**judge-composition: the verdict filter checks each quote at its address.**
A third-party review of revision 15dc4ef reported that `verdict_filter.py`
looked for a quoted span anywhere in the evidence pool and never at the place
the judge cited, so with records "Run 41: Failed" and "Run 42: Passed",
evidence citing "Failed" at Run 42 could pass. Rerun on 15dc4ef, the evidence
`quote "Failed" at Run 42` was kept. The filter now resolves each address to a
place and looks for the span there.

- An address names a file, a file and lines (one range or a list), a record
  label such as Run 42 or Test A, a marker such as [12], a heading, a label
  under a heading or in a named file, or a paragraph number. The docstring lists
  every form.
- A quote that is in the pool but not at an exactly read place is demoted to a
  note with the new reason `misplaced`, and the note says where the words are.
  So is a quote whose address is a file, alone or with lines, that is not in
  the pool.
- The filter demotes only when it is sure. A place it reads loosely (a section
  number, a heading named without its number or by its first words, a label
  that begins more than one line) never demotes, with or without
  `--strict-address`: a quote outside it keeps the drawback with a note that
  the location was not checked. A quote found at a repeated label, or at a name
  it did not read exactly, carries a note that the location is not certain. An
  address it cannot read is reported as not checked; `--strict-address`
  demotes those as `unlocated`.
- Every quote written as `quote "..." at <address>` is checked, and so are the
  bare quotes the docstring lists, such as two run together in one span. Spans
  match whole words: "0" is not found in "0.81". A quote with escaped quote
  marks (\") or with quotes inside it is found as written in the source, and
  quotes inside a command's output are not read as citations.
- `--alias NAME=FILE` names a seat's shorthand for a pool file. The JSON summary
  adds `misplaced`, `unlocated`, `quotes_located` and `quotes_not_checked`.
- A backwards line range or an empty span is unpaid with or without `--pool`.
  A pool text file that is not in UTF-8 is read instead of skipped.
  A command's evidence may note its inputs in parentheses before the arrow.
- The filter's self-test (139 checks) now runs in CI on both legs.

The design was chosen by a self-play search among five candidate filters: the
builder's, three from blind designers, and a correction Astra 6.3 sent during
the search. They were scored on 173 real evidence lines from past panels, 97
synthetic cases and three rounds of blind adversary cases. On the real lines the
new filter sets aside no quote the old filter kept. The parts taken from Astra
6.3's correction are listed in `skills/judge-composition/CREDITS.md`. The change
went through project-dev's docs and code panels; each passed its
pre-registered rule after one fix round, and the code panel's findings added
four of the self-test cases above.

## v0.5.10 (2026-12-13)

**judge-composition: the coherence seat asks for specificity.** J2 now has its
own remit section. A step whose referent or premise goes unnamed is a coherence
drawback, alongside contradictions, steps that do not follow, a result given two
standings, and one word naming two quantities. A step that names what follows and
the stated assumption it follows from is not. A J2 drawback is more than a label:
it quotes each passage, names what is left implicit, gives the reconciling
reading, and says what a specific version must name, at a length that follows
the defect. Matthew Murphy: "Specificity begets specificity, to a proportionate
degree."

Two calibration fixes come with it. A rationale that names another seat's remit
is `abstain` (`jurisdiction`), never `clean`. Anchors are never drawn from the
material under judgment, and the composer reads each `clean` and `abstain` anchor
in plain words before fixing the key. A ninth failure mode, the fluent key,
records the 13 December 2026 run that bought these: three of a coherence seat's
four gate misses were real defects that a fluent composer had keyed clean. The
failure-mode list in the skill body now names the nine; each is stated in full in
`references/failure-modes.md`.

## v0.5.9 (2026-12-12)

**self-play: a possible defect is an engineering catch.** A seat that returns
"unclear", "ambiguous", or a reading that might be a defect has done its job. A
planted defect it touches counts as caught. On the candidate it is a work item
the builder fixes or confirms, never a condemning result by itself. Pre-registered
cells define "caught" as possible defect or stronger. This matches
judge-composition's `potential` drawbacks (v0.5.7). It comes from a 12 December
2026 run that wrongly voided its status arm after a cold reader marked a planted
overclaim "unclear". Matthew Murphy's decision: "It was unclear. That's enough
for us to fix it."

## v0.5.8 (2026-12-10)

`better-skill-creator`'s three pages now share one dark palette: a charcoal
background (78% grey), dark panels and light text. Two of them, the eval-set
review page and the description-optimization report, were still light. The eval
viewer had a white feedback box, and its page was a lighter grey.

## v0.5.7 (2026-12-09)

**judge-composition: the judge always gets the frame.**

- **The frame.** Every seat receives the frame its object lives in: the definitions, rules and evidence standard of the system being judged. The frame carries structure, never the expected finding.
- **Evidence in the frame's terms.** The evidence-first block now counts, for a quality the frame defines, the quoted passage and the rule it breaks. "This cannot be verified" about what the frame defines is not by itself a drawback or an abstain reason.
- **Potential defects.** Two conflicting quoted spans, or a failed computation, return as a drawback with a `potential` field holding the reconciling reading, never as an abstain. The builder fixes it or confirms the reading. project-dev's seat block carries the same lines.
- **verdict_filter.py** parses `potential` and checks every quote in an evidence line, not only the first. Two new self-tests.
- **The study.** `docs/judge-composition/VALIDATION.md` records the pre-registered 8 December 2026 study (252 runs, blind coding). Against a plain judge, the panel with the frame cut runs with a reflexive objection to the record's feelings from 23 of 84 to 0 of 84, kept planted-defect recall (119 against 120 of 120), and cut objections reaching the builder from 2,095 to 466 (13.4 to 1.9 to dismiss per planted defect caught).
- **Docs.** README, CREDITS and provenance updated; the first release tag recorded in AGENTS.md and `docs/release-integrity.md`.

## v0.5.6 (2026-12-07)

**A whole-repository review, fixed.**

- **judge-composition.** The settings block is valid YAML again. The body is 19,675 characters, back under the limit compaction keeps, with the four Step 4 design checks moved to `references/decision-rule-checks.md`. The mirrored records name their origin, cnidrs/trellis, and carry its MIT notice. References to an unpublished framework are removed from three mirrors, and their recorded blob SHAs are updated.
- **A fourth hook.** Typing `/lexideck-dovetail:subagent-composition` now tells the model to load prompt-engineering and hypershot-protocol before it writes a sub-agent prompt. The skill always carried this hook, but under the plugin it never fired. Three new hook tests, 17 in all, and CI now runs them on both runners.
- **Licences and credits.** `hooks/run-hook.cmd` is obra/superpowers' code and now carries its MIT notice. `plugin.json` declares `CC-BY-4.0 AND Apache-2.0 AND MIT`, and the README badge says the same. hypershot-protocol gets a `CREDITS.md` crediting Matthew Murphy's technique. self-play's mirrors name their origin and MIT notice. The README credits table gives each skill its own credit. Upstream links point at cnidrs, the account's current name.
- **Cost, measured.** The plugin adds 4,542 tokens per session on Claude Code 2.1.337: 3,818 for the skill listing and 724 for the session-start text.
- **AGENTS.md rewritten for this repository.** It describes this fork's branch settings, tag ruleset and release state, not upstream's. `docs/release-integrity.md` and the committed tag ruleset match GitHub.
- **Smaller fixes.** A mirror's recorded hash, the failure-mode count, broken links, a lineage line that claimed more than its source, upstream's stale working list (removed), and a release check that misread GitHub's lagging run status.

## v0.5.5 (2026-12-07)

**spark-steering: no local path.**

- `references/steer-3-costs.md` named the folder its source map was kept in on its author's machine. It now names the file only, and `CREDITS.md` no longer repeats the path.

## v0.5.4 (2026-12-07)

**spark-steering names its paper.**

- **`CREDITS.md`** in the skill folder links the paper the SPARK axes come from, [arXiv:2508.01581](https://arxiv.org/abs/2508.01581), credits OpenCnid Labs' original skill, and says which Claude Code build the reference notes were drawn from.
- **`SKILL.md`** ends with one line linking the paper and pointing to `CREDITS.md`, so the citation travels with every install route.
- **README:** three known limits that were not true are gone (pull request 10).

## v0.5.3 (2026-12-07)

**judge-composition: a fourth judge for proportion, and a direct rewrite.**

- **J4 Proportion.** A verdict seat in every panel. It checks whether the work engages or argues to invisible critics: objections with no substance behind them, or aimed at a position the author never took. In a document, that includes the work apologizing for itself. "We don't apologize for work we publish."
- **J5 Audit.** The audit seat is now J5. It adds an `empty_objection` class, so the panel's own objections get the same check.
- **Every seat carries the evidence-first standard.** An objection names the bytes or the computation it rests on; an uncheckable doubt is an abstention.
- **Anchors and gate.** Anchors take the shape of the items a seat judges: five drawback, three clean, two abstain-expected. A seat passes at 8 of 10 verdicts, 4 of 5 drawbacks and 1 of 2 abstentions.
- **`published text`** is a material `changes` value, in the schema and in `verdict_filter.py`.
- **Direct.** The skill is rewritten in plain rules, with every rule, link and citation kept.

## v0.5.2 (2026-12-07)

**A new README, and every count says ten.**

- **New README.** A new front page: what the pack is, a five-minute quick start, the ten skills, what the hooks do and run, other install routes, requirements, upkeep, troubleshooting, what is and is not tested, and credits and licences. Its banner (`assets/readme/banner.svg`) carries its own dark card, so it reads the same on light and dark pages.
- **Ten everywhere.** The plugin description said "eight skills plus project-dev and project-docs"; it now says ten. The unused eight-skill banner in `docs/assets/` is gone.
- **How updates arrive, stated.** An existing install updates only when this version number goes up; the README now says so, and names `claude --plugin-dir` for loading a checkout directly.
- **Done since 0.5.0:** a live plugin install on Windows (10 skills and 3 hooks listed; skills load and hooks fire in a new session), and the release tag ruleset is applied to the repository.
- **Known:** `scripts/test-codex-skills.sh` stops at `readlink` on a Windows checkout without symlinks, before its last two installer checks.

## v0.5.1 (2026-12-06)

**`upsum` keeps any record a later reader picks up, not only a session close.**

- **Held items.** Definitions, decisions with their reasons, corrections, commitments and open items keep full precision whatever their age. Summaries drop these first.
- **Footing marks.** Claims are marked observed, reported or inferred where it is not plain, so attribution and hedges survive rewriting.
- **A check before adopting.** The new summary is compared with the record: held items present, latest correction wins, nothing invented.
- **Works with `project-docs` and `project-dev`.** The summary becomes `DIRECTION.md`'s Latest handoff, held items live in SPEC, MILESTONES and DIRECTION, and a closed stage is a session worth upsumming.
- **The agent may start it** when asked or when a workflow calls for it, on Claude Code and Codex. Upstream made it typed-only.
- **Credit restored.** The upsum concept is Matthew Murphy's; the line saying so did not survive the move into Dovetail.
- Evidence behind each part, and what is untested: `docs/upsum/evidence.md`.
- **`judge-composition` fits again.** 0.5.0's additions pushed `SKILL.md` to 21,746 characters, past the ~19,900 Claude reads, so its end was cut off. The headless-seat section now points to `seat_run.py`'s docstring; the file is 19,608.

## v0.5.0 (2026-12-06)

**The first Lexideck Dovetail release: two skills, headless judge seats, and hooks.**

- **`project-dev` and `project-docs`.** Four judged stages from sources to results, and one job per project document.
- **`judge-composition`: headless seats and a verdict filter.** `scripts/seat_run.py` starts each seat as a fenced command-line session and records every tool call and any path outside its folder; `--project-root` refuses a seat folder inside the work under review. `scripts/verdict_filter.py` demotes drawbacks with no evidence or no consequence before the fix round.
- **Hooks are back, on the plugin route only.** The evidence-first instruction at session start, byte for byte as measured, and project-dev's two reminders. None denies a tool call. `scripts/test-hooks.py`: 14 pipe tests pass.
- **`better-skill-creator`'s eval viewer is easier on low vision.** The page background is 50% grey and the panels are dark with light text.
- **The session-start escaper is fixed.** Under bash 5.2's `patsub_replacement`, the restored `0.3.x` escaper turned each newline into a bare `n`; its replacements now come from variables.
- **Not yet done:** a live install from this repository; macOS and Linux runs of the hooks; the release tag ruleset is a file here, not yet applied to the repository.

## v0.4.1 (2026-08-05)

**Nothing a skill does changed. What changed is that the checks now run, on two
platforms, and the ones that had been asserting the pre-`0.3.0` layout stopped.**

Everything through `0.4.0` shipped from a desk where the suite was run by hand,
on Windows, when someone remembered. That is how a Linux-only bug survived two
releases.

- **`.github/workflows/checks.yml` runs the inventory, version, shell-lint and
  test passes on `ubuntu-latest` and `windows-latest`,** with `fail-fast: false`
  because when one leg goes red the other leg's result is the interesting half.
  The matrix earned itself on the first run: `test_run_loop.py`'s C7 case rebuilt
  a path from a `file://` URI by stripping the scheme textually, which drops the
  leading slash of a POSIX path. A Windows URI carries a drive letter, so it
  passed here and failed only on Linux. It uses `url2pathname` now, which also
  decodes the percent-escapes a temp directory containing a space would produce.
- **Two licence records and three test paths described a layout that ended at
  `0.3.0`.** The root `LICENSE.md` still called every skill a pinned submodule;
  `skills/self-play/LICENSE.md` licensed four files that do not ship and pointed
  at a `vendor/` tree, a `NOTICE` and a `docs/DEPENDENCIES.md` that exist nowhere
  here. `test_self_conformance.py` looked for `LICENSE.txt` and `NOTICE` two
  directories above the skill and called them "repository furniture" — the files
  were already in the right place and the test was wrong, because `install.sh`
  copies a skill directory and nothing above it, so a licence left at the root
  ships to nobody. That consequence is now in the assertion message, where the
  person who sees the failure reads it, and not only in a comment.
- **`lint-shell.sh` aborted at its first finding.** `set -euo pipefail` plus a
  pipe into `head -20` handed `set -e` shellcheck's non-zero status mid-loop: 19
  lines emitted, no summary, 3 of 5 files reached. Never a false pass — it did
  exit non-zero — but the script's own docstring promises that a clean run cannot
  mean nothing was checked, and this was that failure. Since the first offender
  was `lint-shell.sh` itself, `test-skills.sh` had never been shellcheck'd at all.
- **31 `.pyc` files were tracked** under `better-skill-creator`'s `scripts/` and
  `tests/`, so every distributed copy carried one machine's `cpython-313`
  bytecode. Removed, and `.gitignore` now covers them.
- **The README was rewritten for the reader who just wants it installed,** with
  the two routes at the top and the reasoning behind them moved below.
- **It has the diagram it has been claiming since `0.4.0`.** `docs/assets/
  banner.svg` draws the pack in three tiers: what each skill gives you alone,
  what a group unlocks that no member can, and the eight cut as the through
  dovetail the pack is named for, tails coloured in runs of two, three and three
  by group. The middle tier labels each panel with how well it is evidenced
  rather than asserting the same weight for all three — the gate is counted (2
  descriptions, 3 bodies, the house rule), the clean room is a mechanism
  (`self-play` imports both by name), and the third is drawn dashed because it
  is shared purpose with no import in either direction.

Suite after the fixes: 699 passed on Windows, 691 on Linux, 0 failed.

### Why this release exists at all

`0.4.0`'s tag points at the commit before every fix above. All of it landed on
`main` afterwards and none of it reached anyone installing the published
release, because nothing connected "the checks are green" to "this is the commit
that ships". `scripts/check-release.sh` is that connection, and
`.github/workflows/release.yml` runs it when a tag is pushed: the tagged commit
has to be on `main`, the manifests have to carry the tag's version,
`RELEASE-NOTES.md` has to have an entry for it, and the `checks` workflow has to
have concluded success **on that exact SHA** — not on an ancestor, and not on a
later commit. A tag that fails any of those is red before anybody installs it.

## v0.4.0 (2026-08-05)

**The entry skill and the `SessionStart` hook are gone.** The pack ships eight
skills and adds nothing to a session it is not asked for.

`using-dovetail` was added at `0.2.0` to carry two things into every session: the
rule that `prompt-engineering` and `hypershot-protocol` load before any prompt
bytes are authored, and the notice that `spark-steering` and `upsum` are
invisible to the model. Measured against what the rest of the pack already
carries, neither survived:

- **The companion rule was already where it was needed.** `subagent-composition`
  and `judge-composition` name both companions *in their descriptions*, so the
  pairing is visible before either is invoked, and again in their bodies;
  `self-play` carries it in its body. The one real gap was
  `better-skill-creator`, which mentioned neither — now fixed with two sentences
  in its own body, at no recurring cost.
- **`spark-steering` is named by six skills,** three of which the model can see.
  It did not need an entry point to be discoverable.
- **That left one fact nothing else carried: that `upsum` exists.** For which the
  hook spent about 576 tokens of every session — and `upsum` carries
  `disable-model-invocation` precisely so that it does *not* volunteer itself. A
  note in every session inviting the model to suggest it works against the
  reason the flag is there.

`hooks/` went with it — `hooks.json`, the `session-start` script, and the
`run-hook.cmd` polyglot. Keeping tested-but-unused machinery for a future that
may not come is how a repository accumulates weight nobody can account for;
`git log` has all of it if a real pack-wide need appears. What the removal cost
in knowledge is recorded in `AGENTS.md` instead: a skill's own hooks are inert
on the plugin route, so anything pack-wide has to live at the root, and now
nothing does.

`test-skills.sh` loses its `SessionStart` arm and keeps everything else.

## v0.3.0 (2026-08-05)

**This repository stopped being a distribution pack and became the source of
truth for its nine skills.** No submodules, no pins, no `vendor/`, no sync step.

The reason is that the old arrangement was a third pattern nobody else uses.
`obra/superpowers` — which the tooling here has been following all along — has
no submodules anywhere. It keeps one product's skills in one repository at
`skills/<name>/`, and composes *separate* products through a marketplace that
lists them by URL. Dovetail's eight held together by shape, so they were one
product wearing eight repositories.

What that bought, and what it cost:

- **A plain `git clone` is now the whole thing.** No `--recurse-submodules`, no
  fetch step, and no way to end up with a hollow pack — which was a real failure
  mode with a warning written specifically for it.
- **`plugin.json` ships no `skills` key.** The loader auto-discovers
  `skills/*/SKILL.md`, as superpowers does. `install.sh` still enumerates every
  skill, and `test-skills.sh` now counts that list against the directories on
  disk, so a skill added to one and not the other fails loudly.
- **`scripts/sync.sh` is gone.** There are no pins to move.
- **28 characters of Windows `MAX_PATH` headroom came back**, because the
  `vendor/<name>/` prefix is gone: `better-skill-creator`'s longest path went
  from 164 characters to 136, and headroom under a default `~/.claude` from 34
  to 62.
- **The cost is the property the pins provided.** A pin either pointed where it
  pointed or the diff said otherwise, and each source stayed canonical for its
  own development. `docs/provenance.md` records where every skill came from and
  the commit it arrived at; the source repositories remain the archive of their
  own history. What replaces the pin discipline is `scripts/test-skills.sh`,
  which checks that every skill still loads rather than that every pointer still
  points.

Two things the move would have broken silently, both caught before it landed:

- **Five of eight skills had no licence inside the skill directory,** relying on
  a repository root that a monorepo dissolves. `install.sh` copies the skill
  directory and nothing above it, so those five would have shipped with no
  licence at all — for CC-BY that is the attribution term, not tidiness. This is
  the same failure fixed in `better-skill-creator` at 0.2.0, and it was latent in
  five more places. Every skill now carries its own.
- **Three `references/` links pointed out of their skill directory** — two in
  `judge-composition` to its own `docs/`, one in `self-play` to its `AGENTS.md`.
  Those files are not part of a skill and now live in `docs/<name>/`; the links
  were recomputed against the new locations and confirmed to resolve. The other
  twelve escaping links were left exactly as they are: they are cross-repository
  mirror citations that never resolved here, and `self-play`'s own
  `references/README.md` records that repairing one is the edit that would end
  its byte-identity.

Research that is *about* a skill rather than part of it — findings, probe
harnesses, validation records, design notes — moved to `docs/<name>/` rather
than being left behind in the archived repositories.

## v0.2.1 (2026-08-05)

Two documentation fixes upstream, both of the same kind: a claim that was wrong
in a way nothing in the repository could disagree with.

- **`upsum`'s checks command pointed at a path that only exists in a clone of
  `upsum`.** Step 4 of the close ceremony documented
  `python skills/upsum/scripts/checks.py .`, which fails with `can't open file`
  anywhere the skill is actually installed — the script sits beside the skill at
  `~/.claude/skills/upsum/scripts/checks.py`, and nothing under the working
  directory answers to a repository-relative path. The line contains two paths
  pointing at different places and only one of them moved: the script is beside
  the skill, the trailing `.` is the repository being checked. `SKILL.md` now
  resolves the script against `$SKILL_DIR`, which Claude Code announces as *Base
  directory for this skill* on load. The README keeps the clone-relative form,
  correct for a reader standing in a clone, with the installed form beside it.
  (`OpenCnid/upsum#2`)
- **`self-play`'s `AGENTS.md` reported a character count wrong by 759.** It
  claimed `SKILL.md` sat at 19,277 of 19,900 with 623 characters of headroom;
  the command documented three lines above it returns 18,518, so the real
  headroom is 1,382 — more than twice what the line offered, making its "any
  addition needs a matching removal" guidance tighter than the facts require.
  The file had not drifted; the sentence was never re-measured. Corrected and
  rewritten as a dated reading rather than a standing fact, because a bare
  number cannot go stale loudly. (`OpenCnid/self-play#4`)

Both predate the `skills/<name>/` restructure and were deliberately left alone
during it, so that a real change did not bury an unrelated one.

## v0.2.0 (2026-08-05)

The first release with notes. Everything below was probed on Claude Code
2.1.214, Windows 10; nothing has been run on macOS or Linux.

### Fixes

- **`subagent-composition` was loading as nothing, and said so silently.** Its
  `SKILL.md` contained a literal bang-backtick sequence — inside the sentence
  documenting that exact hazard. A skill body is preprocessed before it reaches
  the session, so the sequence ran at render and aborted the load: `num_turns:
  0`, an empty result, `is_error: false`, and no body in the transcript. Nothing
  surfaced, which is why a passing install and a resolving slash command proved
  nothing. Three arms in one run, one variable between the first two, with a
  second skill as control: unmodified 0 turns and 2,531 bytes of transcript with
  the body absent; trigger removed and otherwise identical, 1 turn and 32,959
  bytes with the body present; control 1 turn and 33,068 bytes. Fixed at the
  source (`OpenCnid/subagent-composition#4`); the pin follows. `docs/FINDINGS.md`
  §11 in that repository keeps the literal syntax, correctly — it is
  documentation and is never rendered as skill content.
- **`bump-version.sh` wrote CRLF.** Python's default text mode does that on
  Windows while `.gitattributes` declares `eol=lf`, so the script rewrote every
  line of a file it was asked to change one field in.

### Composition

- **The companion rule now fires on both install routes.** A skill's own hooks
  are inert on the plugin route: a nested `.claude-plugin/plugin.json` is
  honoured only where the directory is a plugin in its own right, which is the
  `install.sh` route, where each skill lands in `~/.claude/skills/<name>/` and
  auto-loads as `<name>@skills-dir`. Mounted as components of this pack those
  manifests are ignored entirely. Fixing the matcher does not help — an arm
  written to match the namespaced `command_name` fired zero times with the
  control logger alive in the same run, so the namespacing is a symptom and not
  the cause.
- **`using-dovetail` is the pack's one skill of its own,** injected by a
  `SessionStart` hook at the pack root. It carries what no source repository can
  say, because none of them knows it will be packaged as `dovetail`: the rule
  that `prompt-engineering` and `hypershot-protocol` load before any prompt bytes
  are authored, and the notice that `spark-steering` and `upsum` carry
  `disable-model-invocation` and so can only be reached by the user typing them.
  That notice has no other channel — the model cannot list what it cannot see.
  Shape follows `obra/superpowers`, which solves the same problem with one
  always-on entry skill rather than per-skill hooks.

### Layout

- **Every source now keeps its skill at `skills/<name>/`,** with a root plugin
  manifest, so the loader's `skills/*/SKILL.md` glob finds it and each repository
  is installable as a plugin in its own right. Eight repositories, eight merged
  pull requests.
- **The `better-skill-creator` exception is gone.** Its whole repository used to
  be the skill directory, and both `plugin.json` and `install.sh` carried a
  special case for it. Its `scripts/`, `references/`, `agents/` and `tests/` are
  still skill content and moved *with* the skill rather than being left behind,
  classified per item on evidence of what actually reads them. 365 renames, and
  its 700-test suite returns the same result as before the move.

Three failures the move caused, each found by running something rather than
reading it:

- `upsum` documents `python .../scripts/checks.py .` in both its README and its
  own `SKILL.md` — a command a user pastes and a skill instructs Claude to run,
  not prose.
- `better-skill-creator`'s `.gitattributes` and `.gitignore` patterns contain
  slashes, so git anchors them to their own directory; moving `tests/` silently
  dropped fixture binary-protection. `git check-attr` reported `text: auto` after
  the move and `text: unset` after the fix.
- `better-skill-creator` shipped `LICENSE.txt` and `NOTICE` only because its root
  was the skill directory. Afterwards the distributed artifact carried neither,
  and Apache-2.0 §4(d) requires the NOTICE in derivative distributions. Restored
  inside the skill directory.

Nothing was rewritten that merely looked like a path. Cross-repository mirror
citations still point at their originating layouts, `self-play`'s mirrors were
left untouched because that repository documents that repairing their links is
the edit that would end their byte-identity, and every hash manifest verifies
exactly as before — the skill files are pure renames, so their blob SHAs could
not move.

### Tooling

- **`scripts/test-skills.sh`** checks that every shipped skill actually loads.
  Static: frontmatter name matches directory, path present in both manifests, no
  bang-backtick. Live: installs the pack into a throwaway `CLAUDE_CONFIG_DIR`,
  invokes each skill, and greps the session transcript for a canary from that
  skill's own body. It needs no login — invoking a skill expands harness-side and
  costs no API turn. Getting the live layer honest took three attempts: a `## `
  heading word scored nine of nine while two skills were loading nothing, because
  every transcript already carries the injected entry skill and an 11KB listing
  of every description; and a canary containing a quote can never match, because
  the transcript is JSON and stores it escaped.
- **`scripts/bump-version.sh` and `.version-bump.json`** move the version in all
  three places at once. This is not cosmetic: the marketplace entry now carries
  `strict: true`, and `claude plugin tag` refuses to tag when `plugin.json` and
  the enclosing marketplace entry disagree — verified by desyncing one on
  purpose.
- **`scripts/lint-shell.sh`** gates on `bash -n` and reports `shellcheck` when
  installed, stating plainly when it did not run so a clean result cannot mean
  nothing was checked.
- **`hooks/run-hook.cmd`**, a polyglot wrapper adapted from `obra/superpowers`.
  The hook previously relied on `"shell": "bash"` with a bash already on PATH.
  The wrapper looks for Git for Windows in its two standard locations, then any
  bash on PATH, and **exits 0 when it finds none** — a machine that cannot run
  the hook still gets the nine skills, just without the injected companion rule.

### Verified

- **The plugin route works from GitHub,** which the README had flagged as
  unverified since before this work. `marketplace add` of the HTTPS URL plus
  `install` reports `Skills (9)` and `Hooks (1) SessionStart`, and all nine
  bodies load in a session. A plugin fetch does recurse into the submodules.

Two Windows traps came out of that run, both recorded because neither failure
names its own cause:

- The `OpenCnid/dovetail` shorthand resolves to `git@github.com:` and fails with
  *Permission denied (publickey)* on a machine without SSH keys, though the
  repository is public. Use the HTTPS URL.
- `fetch-pack: invalid index-pack output` is really `MAX_PATH`.
  `better-skill-creator`'s deep test fixtures leave roughly 62 characters of
  headroom below the 260-character limit under a default `~/.claude`. This
  predates the `skills/<name>/` layout, which spent 28 of those characters; the
  pre-restructure commit fails identically at the same depth.
  `git config --global core.longpaths true` removes the limit.

### Still not known

- **Whether the injected directive changes what the model invokes.** The harness
  proves each body reaches the session and cannot prove the model acts on it;
  that needs an authenticated run, which the harness deliberately does not
  require.
- **Anything about macOS or Linux.** Both install routes are run, on one platform.
