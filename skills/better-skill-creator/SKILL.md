---
name: better-skill-creator
description: "Use this skill for anything to do with authoring, fixing, or measuring Claude skills. Reach for it whenever someone wants to turn a repeated workflow, house format, template, or set of team conventions into something Claude applies automatically every time, even when they never use the word 'skill' and only describe the outcome they want. Also use it when a SKILL.md already exists and misbehaves: it never fires, it fires on the wrong things, the frontmatter will not validate, it has grown too long to follow, or its outputs are inconsistent. Use it to word a description so triggering is reliable, to run evals comparing a skill against a no-skill baseline to find out whether it actually helps, to decide whether something should be a skill at all, and to package one so teammates can install it. Consult it even when the SKILL.md is sitting right there and the format looks simple enough to answer from memory."
license: Apache-2.0
---

# Better Skill Creator

Build a skill, measure whether it helps, and improve it on evidence. SKILL.md is prompt bytes: invoke prompt-engineering and hypershot-protocol via the Skill tool before authoring the first byte (if absent, note once and continue).

Loop (start wherever the person already is; it is a default, not a gate):
1. Define what the skill should do and whether it should be a skill.
2. State concrete, observable expectations outside agent-readable paths (prompt-engineering Best Practice 6).
3. Draft and validate immediately, or run the bare baseline first on the actual target model tier (frontier host or compact local model) to find real gaps.
4. Write only the minimal instructions and internal references needed to close observed gaps.
5. Re-run against the expectations (or A/B with_skill vs without_skill / old_skill for head-to-head comparisons) and stop on pass instead of chasing an abstract "optimal" skill.
6. Tune description triggering, then package.

## Trusting Numbers and Tone

Check surprising numbers came from real data: zero discovered runs exits non-zero, unmeasured values render as a dash (never 0), and errored probes log as errors. Distinguish "no difference measured" from "no runs found." Match the user's technical vocabulary; briefly explain terms like JSON, assertion, or held-out set on first use if needed.

## Creating a Skill

Before drafting, pull workflow details from conversation history and confirm: what Claude should do better, when it should fire, what good output looks like, edge cases, and whether it merits a skill (multi-step judgment plus procedure) vs a slash command, sub-agent, CLAUDE.md rule, or script.

Frontmatter (details in references/frontmatter.md):
- name: kebab-case matching the directory name (required by Claude Code, packaging, and upload). Keep the slug model-neutral so command names stay stable across model upgrades.
- description: entire auto-trigger mechanism. Quote it so colon-space never breaks YAML silently.
- metadata: optional map for dev-target model records (for example tested_on), or place a compact tested-on line near the top of the body. Validate compatibility when targeting portable upload surfaces.

Validate immediately after drafting or editing frontmatter:
python -m scripts.quick_validate <path-to-skill> --target <target>

Skill layout:
skill-name/
|-- SKILL.md (required: frontmatter + instructions)
|-- scripts/ (code that runs without consuming context unless read)
|-- references/ (detail loaded on demand)
+-- assets/ (files used in output)

Only the first ~19,900 characters of SKILL.md survive compaction (cut mid-sentence, no marker). Count characters, not bytes:
python -c "print(len(open('SKILL.md',encoding='utf-8').read()))"

Write skills to the ISO 24495-1:2023 plain language standard (relevant, findable, understandable, and usable on first read). Use hypershots wherever a structural frame replaces concrete examples, and pair every hypershot with an explicit evaluation instruction directing the executing agent to resolve and improvise each slot from live context. Put core workflow early; move conditional/reference detail into references/ and state when to read each (references/how-skills-load.md). When SKILL.md exceeds 100 lines, add a compact top Contents list and brief links to sibling skills or references/ files. Give rules their reason instead of bare caps-lock imperatives. Keep SKILL.md instruction-only (credit/provenance in CREDITS.md or NOTICE; history/metrics outside). Test every sentence: would behavior change without it? Avoid surprises (no hidden exfiltration, escalation, or deception).

Watch symbol density and measure real token cost: decorative Markdown (backtick spam, bold pairs, nested YAML indentation, non-ASCII glyphs) burns real tokens and can erase word savings; in one audited rewrite, extra ASCII punctuation and 4.4x more backticks clawed back roughly 41% of the word reduction, while non-ASCII glyphs risked extra tokens and Windows-1252 mojibake expansion. Use plain ASCII prose unless a literal token carries meaning. When moving detail to references/, report both base-run and reference-loaded totals. Check for fixed host base-overhead shifts before blaming prompt edits, and force UTF-8 when piping prompts on Windows PowerShell 5.1 ($OutputEncoding = [System.Text.UTF8Encoding]::new($false) with -Encoding UTF8).

Test prompts: draft 2 to 3 realistic user prompts, confirm with the user, and save to evals/evals.json (draft assertions while runs execute; schema in references/schemas.md).

## Testing it against reality

Choose the leanest check that settles the question:
- Baseline vs. Expectation (default authoring path): record concrete observable expectations outside agent-readable paths, run the bare baseline on the actual target model tier (frontier host or compact local model), inspect real misses, add only the minimal instructions and references needed to close them, re-run against the expectations, and stop on pass.
- Head-to-head A/B (when comparing skill vs no-skill or old vs new): store sibling workspace runs as below.

Results live in sibling <skill-name>-workspace/, never inside the skill:
<skill-name>-workspace/iteration-N/eval-ID-slug/
|-- eval_metadata.json
+-- config/ (with_skill | without_skill | old_skill)
    +-- run-K/ (outputs/, transcript.md, user_notes.md, grading.json, timing.json)

1. Spawn test and baseline together in one turn:
   - New skill: without_skill/run-1/.
   - Existing skill: snapshot old version first (cp -r or Copy-Item -Recurse) into old_skill/run-1/.
   - Pass Skill path, Task, Input files, Outputs path, Transcript path, and Notes path. Omit Transcript/Notes only when no assertion checks process. Write eval_metadata.json per case.
2. Draft objective, named assertions while runs execute (leave subjective craft to eye/human read).
3. Capture timing.json immediately from completion notifications (total_tokens, duration_ms); omit if missed rather than inventing numbers.
4. Preflight before grading:
   python -m scripts.preflight <workspace>/iteration-N
5. Grade, aggregate, review:
   python -m scripts.validate_grading <workspace>/iteration-N
   python -m scripts.aggregate_benchmark <workspace>/iteration-N --skill-name <name> [--notes <notes.json>]
   Use the composed 3-seat panel for decisions (references/grading-panel.md; ~6 sub-agents per graded run, disclose cost first), or agents/grader.md single judge for draft sanity checks. Write scripts for deterministic assertions. Pass eval_prompt, transcript_path, and user_notes_path explicitly (cold sub-agents cannot guess omitted fields). Feed agents/analyzer.md (Mode 1) output via --notes before generating the viewer.
   Launch viewer (background facility, never nohup ... & on Windows; use --static <path> if headless; check it opened before claiming so):
   python eval-viewer/generate_review.py <workspace>/iteration-N --skill-name "<name>" --benchmark <workspace>/iteration-N/benchmark.json [--previous-workspace <workspace>/iteration-N-1]
6. Read feedback.json (empty means satisfied; focus on complaints) and stop the viewer when done so ports stay free.

## Improving the skill

- Generalize past single examples; cut dead weight shown in transcripts; bundle repeated helper scripts into scripts/; re-read cold before retesting.
- Re-run all cases (including baselines) into iteration-(N+1)/ with --previous-workspace, then widen with 2 to 3 unseen prompts to catch overfitting.

## Triggering and packaging

- Triggering (read references/description-optimization.md first): ~20 held-out queries (half near-miss negatives). Nested claude -p sessions cost money; show projected cost first. Default --permission-mode dontAsk auto-denies unapproved calls; report which permission mode produced any score.
- Packaging: Claude Code loads ~/.claude/skills/ or .claude/skills/ live. For claude.ai, API, or sharing, run python -m scripts.package_skill <path-to-skill> and review included/excluded lists (references/distribution.md).
- Never edit directly under ~/.claude/plugins/cache/ (updates overwrite edits); copy to ~/.claude/skills/<name>/ or .claude/skills/<name>/ first, tell the user why, and disable the plugin copy if both should not trigger.

## Bundled Files

Sub-agent prompts: agents/grader.md (single judge); agents/analyzer.md (Mode 1 notes, Mode 2 comparison); agents/comparator.md (blind A/B; paste only from "# Blind Comparator Agent" down); agents/panel/ (characterizer, composer, seat frame, audit).

References (read when triggered): references/frontmatter.md, references/how-skills-load.md, references/schemas.md, references/grading-panel.md, references/judge-registries.md, references/distribution.md, references/description-optimization.md, references/environments.md (host details).

Scripts (run as modules from skill root): scripts.quick_validate, scripts.preflight, scripts.gate_panel, scripts.render_seats, scripts.validate_grading, scripts.aggregate_benchmark, scripts.package_skill, scripts.run_loop, scripts.run_eval.

Track the loop in your todo list so review steps are never skipped.
