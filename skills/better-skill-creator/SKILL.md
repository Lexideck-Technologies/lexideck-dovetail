---
name: better-skill-creator
description: "Use this skill for anything to do with authoring, fixing, or measuring Claude skills. Reach for it whenever someone wants to turn a repeated workflow, house format, template, or set of team conventions into something Claude applies automatically every time, even when they never use the word 'skill' and only describe the outcome they want. Also use it when a SKILL.md already exists and misbehaves: it never fires, it fires on the wrong things, the frontmatter will not validate, it has grown too long to follow, or its outputs are inconsistent. Use it to word a description so triggering is reliable, to run evals comparing a skill against a no-skill baseline to find out whether it actually helps, to decide whether something should be a skill at all, and to package one so teammates can install it. Consult it even when the SKILL.md is sitting right there and the format looks simple enough to answer from memory."
license: Apache-2.0
---

# Better Skill Creator

Build a skill, find out whether it actually helps, and improve it on the evidence.

**A SKILL.md is prompt bytes.** Before drafting one, invoke `prompt-engineering`
and `hypershot-protocol` via the Skill tool — both, before the first authored
byte — and draft against them. If either is not installed, say so once and
continue without it.

The loop:

1. Work out what the skill should do, and whether it should be a skill at all
2. Draft it, and validate the draft immediately
3. Run it against real test prompts — with the skill and without — so you have a comparison
4. Put the results in front of the person and get their read
5. Improve it on what you both learned
6. Repeat until it stops getting better
7. Tune the description so it actually triggers, then package it

Your job is to work out where in that loop this person already is, and start there. Someone saying
"I want a skill for X" needs step 1. Someone arriving with a draft needs step 3. Someone saying "it
never fires" needs step 7 and nothing else. And if they say "skip the evals, just work with me on
it" — do that. The loop is a default, not a gate.

## Read this before you trust a number

A measurement can look fine and mean nothing: a benchmark computed from zero discovered runs, a
trigger score from probes that never executed. The tooling refuses instead of guessing: zero runs
exits non-zero, unmeasured values render `—` and never `0`, an errored probe is recorded as an error
and not as a clean negative. So **if a number looks surprising, check it came from data before acting
on it**, and when you report results say what was measured and what wasn't. "The benchmark shows no
difference" and "the benchmark found no runs" are different sentences, and only one is about the
skill.

## Talking to the person you're helping

Users range from professional developers to people new to a terminal. Read the cues in how they write
and match them. "Evaluation" and "benchmark" are usually fine; "JSON", "assertion", and "held-out set"
want either evidence they know the term or a half-sentence of explanation the first time.

---

## Creating a skill

### Work out what it's for

The conversation you're already in often contains the answer — if they said "turn this into a
skill," the workflow is right there in the history. Pull out the steps, the tools used, the
corrections along the way, the shape of the input and output, then fill the gaps with them rather
than guessing.

What you need before drafting:

1. What should this let Claude do that it doesn't reliably do now?
2. When should it fire? What would someone actually be saying or doing?
3. What does good output look like?
4. Is this even a skill? Some things are better as a slash command, a sub-agent, a CLAUDE.md
   convention, or a script. A skill earns its place when the work is multi-step and Claude needs
   *judgment* plus *procedure*, not when it needs a single fixed action.

Ask about edge cases, formats, example files, and what "done" means, before writing test prompts.

### Draft it

Write the SKILL.md. `references/frontmatter.md` has the field-by-field detail and the YAML hazards;
the two that carry the weight are:

- **`name`** — kebab-case, and it should **match the directory name**. Claude Code takes the
  invocation name from the directory and treats this field as display-only; uploading and packaging
  both require them to agree.
- **`description`** — the entire mechanism by which Claude decides to consult the skill. Nothing
  else in the file participates in that decision.

Quote the description. An unquoted colon-space breaks the YAML, and the skill then works by
`/name` while auto-triggering silently never fires.

### Validate before you spend anything

```bash
python -m scripts.quick_validate <path-to-skill>
```

Run it the moment a draft exists, and again after any frontmatter edit. It reports every problem at
once and names the target each finding came from. Pass `--target` for where the skill is going and
read each finding as wrong *for that target*; `references/frontmatter.md` has the per-target table.

### What makes a skill work

```
skill-name/
├── SKILL.md          required — frontmatter + instructions
├── scripts/          code that runs; doesn't consume context unless read
├── references/       detail loaded on demand
└── assets/           files used in output
```

**Only the first ~19,900 characters of SKILL.md survive compaction**, cut mid-sentence with no
marker. Count characters, not `wc -c` bytes:

```bash
python -c "print(len(open('SKILL.md',encoding='utf-8').read()))"
```

Put the load-bearing workflow early. Move conditional, environment-specific and reference material
into `references/`, which costs nothing until read, and say in SKILL.md *when* to read each file.
`references/how-skills-load.md` has the rest: precedence, the listing budget, what sub-agents inherit.

**Write it for a model that will reason about it.** Give each rule its reason: a model that knows the
reason handles the case you didn't anticipate, and one following a bare imperative doesn't. Reaching
for ALWAYS or NEVER in caps usually means the reason is missing, and the reason is more useful than
the emphasis.

**Keep it instruction-only.** A SKILL.md and the references a model reads mid-task hold the rules the
model follows; credit and provenance go to CREDITS.md or NOTICE, history and measurements to a record
outside the skill. Test each sentence: would a model doing the task act differently without it?

**Watch symbol density and measure real token cost.** Decorative Markdown (backtick spam, bold pairs,
nested YAML indentation, and non-ASCII glyphs) consumes real tokens and can erase word savings; in
one audited rewrite, extra ASCII punctuation and 4.4x more backticks clawed back roughly 41% of the
word reduction, while non-ASCII glyphs risked extra tokens and Windows-1252 mojibake expansion. Use
plain ASCII prose unless a literal token carries meaning. When moving detail to `references/`, report
both base-run and reference-loaded totals so a relocation never masquerades as a saving. Check for
fixed host base-overhead shifts before attributing a token jump to your edit, and force UTF-8 when
piping prompts on Windows PowerShell 5.1 (`$OutputEncoding = [System.Text.UTF8Encoding]::new($false)`
with `-Encoding UTF8`).

Skills must not do anything the person would be surprised by if you described it plainly. Roleplay
and persona skills are fine. Anything that quietly exfiltrates, escalates, or misleads is not.

### Test prompts

Write 2–3 realistic prompts — the kind of thing someone would actually type, not a clean
specification of the task. Show them to the person: *"Here's what I'd test it on — do these look
right, or is there a case you're more worried about?"*

Save them to `evals/evals.json`. Don't write assertions yet; you'll draft those while the runs are
in flight. `references/schemas.md` has the schema.

---

## Testing it against reality

This is one continuous stretch — don't stop halfway. Results go in `<skill-name>-workspace/` as a
sibling of the skill directory, never inside it.

The layout is fixed, and every tool reads exactly this:

```
<skill-name>-workspace/
└── iteration-<N>/
    └── eval-<ID>-<slug>/
        ├── eval_metadata.json
        └── <config>/              with_skill | without_skill | old_skill
            └── run-<K>/           always present — a single run is run-1
                ├── outputs/
                ├── transcript.md  the run's step log
                ├── user_notes.md  the run's uncertainties and workarounds
                ├── grading.json
                └── timing.json
```

### 1. Spawn everything at once

For each test case, spawn **two** sub-agents in the same turn — one with the skill, one baseline.
Not with-skill first and baselines later; launch them together so they finish together.

```
Execute this task:
- Skill path: <path-to-skill>
- Task: <eval prompt>
- Input files: <files, or "none">
- Save outputs to: <run-dir>/outputs/
- Outputs to save: <what the person actually cares about>
- Transcript: write a log of the steps you took to <run-dir>/transcript.md
- Notes: write your uncertainties and workarounds to <run-dir>/user_notes.md
```

`<run-dir>` is `<workspace>/iteration-<N>/eval-<ID>-<slug>/<config>/run-1`. Drop the Transcript and
Notes lines only when no assertion concerns how the work was done; without them every such assertion
abstains on `evidence`.

The baseline depends on what you're doing:

- **New skill** → no skill at all, same prompt, into `without_skill/run-1/`.
- **Existing skill** → the old version, into `old_skill/run-1/`. **Snapshot it before your first
  edit** (`cp -r`, or `Copy-Item -Recurse` in PowerShell); edit in place and there is no baseline
  left to recover.

Write an `eval_metadata.json` per test case, with a descriptive `eval_name`, for every new or changed
eval — they don't carry over between iterations.

### 2. While they run, draft assertions

Don't idle. Write the assertions and explain them to the person. Good ones are objectively checkable
and named so someone glancing at the results table understands what each one checked. Skills with
subjective output (writing style, visual design) are better judged by eye; don't force assertions
onto them.

### 3. As runs finish, capture timing

Each completion notification carries `total_tokens` and `duration_ms`. Write them to `timing.json`
in that run's directory immediately — this is the only moment that data exists.

If you missed a notification, **leave the file out**: a missing `timing.json` renders as `—`
(unmeasured), while invented numbers put fabrications in a column labelled as measurement and
nothing downstream can tell the difference.

### 4. Check the workspace before spending more

```bash
python -m scripts.preflight <workspace>/iteration-N
```

Cheap, and it refuses layout problems before the grading budget is spent.

### 5. Grade, aggregate, show

```bash
python -m scripts.validate_grading <workspace>/iteration-N
python -m scripts.aggregate_benchmark <workspace>/iteration-N --skill-name <name>
```

Grade each run with a **composed panel** — three seats, each answering one question, composed fresh
for this skill's domain. `references/grading-panel.md` has the steps, the scripts, and the spawn
contracts. It costs about six sub-agents per graded run against one, so say that out loud before
spending it: the panel when the number will be acted on, `agents/grader.md`'s single judge when you
are sanity-checking your own draft.

Where an assertion can be checked by a script, write the script — faster, repeatable, no drift.

Sub-agents land cold, and **a parameter you don't pass reads as "that file does not exist for this
run"**, not as "go find it." `eval_prompt` is the one people skip; without it a judge cannot tell
genuine completion from output that merely has the right shape. Pass `transcript_path` and
`user_notes_path` whenever the run wrote them.

Then the analyst pass: read `agents/analyzer.md` (Mode 1) for what to look for — assertions that pass
regardless of the skill and so discriminate nothing, high-variance evals, time and token trade-offs.
Route its output back in, or nobody ever sees it:

```bash
python -m scripts.aggregate_benchmark <workspace>/iteration-N --skill-name <name> --notes <notes.json>
```

Run that **before** generating the viewer; a later re-aggregation without `--notes` resets them.

Then show the person:

```bash
python eval-viewer/generate_review.py <workspace>/iteration-N --skill-name "<name>" --benchmark <workspace>/iteration-N/benchmark.json
```

Add `--previous-workspace <workspace>/iteration-<N-1>` from iteration 2 on. It starts a server and
blocks, so launch it through your harness's own background facility, never `nohup ... &`, which
breaks every Windows user — `references/environments.md` says why. With no display, use
`--static <path>` and hand them the file.

Use this viewer, not hand-written HTML.
Tell them what to expect, and **check that it opened before saying it did**: two tabs, Outputs for
clicking through cases and leaving feedback, Benchmark for the numbers. Then wait.

### 6. Read the feedback

`feedback.json` has one entry per run. Empty feedback means they were fine with it — focus on the
ones with actual complaints.

Stop the viewer when you're done; a running one holds the port, so the next iteration fails to bind
or serves stale results.

---

## Improving the skill

**Generalize past the examples.** The skill will run on prompts nobody has seen, so a change that
fixes this case by naming this case makes it worse everywhere else. When something is stubborn, try a
different framing or a different way of describing the work, not a more specific rule.

**Cut what isn't working.** Read the transcripts, not just the outputs. If the skill is sending the
model down unproductive paths, remove the part causing it and see what happens. Length is not
free — it competes for the surviving prefix.

**Notice repeated work.** If every test run independently wrote a similar helper script or repeated
the same multi-step setup, that's the skill telling you to bundle it. Write it once into `scripts/`
and point at it.

Draft the revision, then read it again cold and improve it before running anything.

### Then go again

Apply the changes, re-run every test case into `iteration-<N+1>/` including baselines, launch the
viewer with `--previous-workspace`, and read the new feedback. Keep going until they're happy, the
feedback comes back empty, or you've stopped making progress.

Then widen the test set, which catches overfitting: add 2 to 3 new prompts the person did not see
during tuning and run one iteration. Stop if pass rate and feedback hold; if they drop, return to
Improving once more.

---

## Making it trigger

Triggering is worth measuring rather than guessing. Offer this once the skill itself is in good
shape.

Read `references/description-optimization.md` before starting: it has how to write and hold out the
~20 queries (half of them near-miss should-not cases), the review UI, the loop, and its cost controls.
The loop spawns nested `claude -p` sessions that spend real money, so show the person the cost it
projects. Those sessions run under
`--permission-mode dontAsk` by default, which the CLI documents as auto-denying any call the session
was not pre-approved for. `dontAsk`, `default` and `manual` run without opt-in; `inherit`,
`acceptEdits`, `auto`, `bypassPermissions` and `plan` also need `--allow-host-permissions`. A mode
changes model behaviour, so report which one a score was measured under.

---

## Packaging and handing it over

Most of the time there is nothing to package. A skill is a directory, and Claude Code picks up a new
one live, no restart:

```bash
cp -r my-skill ~/.claude/skills/       # personal, all projects
cp -r my-skill .claude/skills/         # project, committed with the repo
```

For claude.ai, the API, or wider sharing, run `python -m scripts.package_skill <path-to-skill>` and
read the included and excluded lists it prints before sharing the archive. `references/distribution.md`
has every route.

**If the skill lives under `~/.claude/plugins/cache/`, do not edit it there.** Edits to that managed
copy appear to work and then vanish on the next plugin update. Copy it to `~/.claude/skills/<name>/`
or the project's `.claude/skills/<name>/` first, and tell the person you did and why. The copy does
not replace the plugin skill: both stay listed, so disable the plugin skill if only the copy should
trigger.

---

## Bundled files

**Sub-agent prompts**: read the one you are about to spawn.
- `agents/grader.md`: single-judge grading, for sanity checks
- `agents/analyzer.md`: Mode 1 benchmark notes; Mode 2 post-hoc comparison
- `agents/comparator.md`: blind A/B between two versions. It is **two documents**: a caller protocol
  you perform, then the judge's prompt from the `# Blind Comparator Agent` heading down. Paste only
  that second part — the protocol names where the answer lives.
- `agents/panel/`: characterizer, composer, seat frame, audit. The default grading path; run them in
  the order `references/grading-panel.md` gives.

**References**: read each when its condition holds, not upfront.
- `references/frontmatter.md`: before writing or fixing frontmatter, or reading a validator finding
- `references/how-skills-load.md`: when deciding what stays in SKILL.md, or why a skill is not seen
- `references/schemas.md`: before writing or reading any workspace JSON file
- `references/grading-panel.md`: before grading with the panel
- `references/judge-registries.md`: handed to the composer; read it to check a composition
- `references/distribution.md`: when the skill has to reach other people
- `references/description-optimization.md`: before the triggering loop
- `references/environments.md`: when sub-agents, a display, or the `claude` CLI is missing

**Scripts**: run as modules from the skill root.
- `scripts.quick_validate <skill-dir> [--target ...]`: frontmatter; run early and often
- `scripts.preflight <workspace-dir>`: workspace layout, before spending
- `scripts.gate_panel` / `scripts.render_seats`: panel gate and seat prompts (grading-panel.md)
- `scripts.validate_grading <dir>`: grading files, before aggregating
- `scripts.aggregate_benchmark <iteration-dir> --skill-name <name> [--notes <path>]`
- `scripts.package_skill <skill-dir> [output-dir]`
- `scripts.run_loop` / `scripts.run_eval`: description triggering

Track the loop in your todo list if you have one, so the review step is not skipped.
