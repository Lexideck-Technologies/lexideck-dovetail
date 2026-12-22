---
name: upsum
description: "Keep a record a later reader can pick up: append what happened to a growing log, hold the items that must not fade at full precision, re-derive a fixed-budget summary whose detail fades with age, check it against the log, and keep the version it replaces. Use when the user asks to upsum, close or hand off a session, or when a workflow calls for compacting a running record, archive or memory. Not for sessions where nothing changed. UPdate and SUMmarize."
---

# Upsum

Two layers. The record grows and is never edited. The summary stays fixed-size and fades in detail with age. Same method for human, cross-agent, or fresh-context readers.

When it runs: when requested or called by a workflow. Skip throwaway sessions; if work occurred and nobody asked, offer it in one line.

## Where things live

| Default path | Lifetime |
|---|---|
| .upsum/RECORD.md | append-only, never edited |
| .upsum/SUMMARY.md | rewritten whole, fixed budget |
| TODO.md | rewritten whole, repo root, human-visible |

Follow existing workflow or repo conventions instead of creating a parallel set.

In a project kept by project-docs, documents carry fading detail:
- summary is DIRECTION.md Latest handoff (replaced each session);
- held items live in SPEC.md (contracts), MILESTONES.md (built features), DIRECTION.md (choices, open work); summary points to them and step 4 verifies presence;
- open items go to DIRECTION.md and unbuilt ⬜ milestones, not TODO.md;
- record stays .upsum/RECORD.md, linked from AGENTS.md.

## 1. Append to the record

Append one dated entry per session; never edit lines above it.

```md
## {ISO_Date} - {Short_Phrase_Naming_The_Session}

Did: {What_Changed_In_Files_Outputs_Or_State_Not_What_Was_Discussed}
Learned: {What_Is_Now_Known_That_Was_Not_Known_Before}
Decided: {Decision_Who_Made_It_And_Why}
Left: {What_Was_Deliberately_Not_Done_And_Why}
```

- Write Did from artifacts (diff, files, outputs), not conversation. A long session can be one line.
- Keep footing visible: mark claims observed (file, output, diff), reported (name source), or inferred.
- Fill Left every time with the real reason ("owner gates it", not "ran out of time").
- If nothing changed, stop; write no empty entry.

## 2. Hold what must not fade

Keep full precision regardless of age for:
- definitions the work depends on;
- decisions (who and why);
- corrections (current truth and what it replaces);
- commitments, constraints, prohibitions;
- still-binding open items.

Surrounding entries may shrink to labels; held items do not. If held items alone exceed the budget, say so and keep them.

## 3. Re-derive the summary at descending resolution

Rewrite whole from the entire current record under a fixed budget (250 words unless specified; allow ~100 chars slack, never grow budget with record size). Where compressed history replaces originals, treat it as the record for its span; pull originals only to check details.

Allocate resolution by recency (entries lose detail, never vanish):

```text
oldest   {Whole_Stretch_Of_Work_Collapsed_To_Its_Label}
  :      {Compressed_To_Its_Outcome_Only}
  :      {Kept_In_Brief_With_Its_One_Distinguishing_Detail}
newest   {Near_Full_Detail_Lightly_Trimmed_Of_Redundancy}
```

Check entry dates first (file order may run either way). Trim the newest entry lightly rather than reducing it to a topic.

## 4. Check before adopting

Compare candidate summary against the record item by item:
- every step-2 held item present at full precision;
- latest correction wins; replaced claims never restated as current;
- no unsupported fact, date, name, number, or certainty level;
- attributions and hedges survive;
- newest entry stays near full detail.

Leave gaps or ambiguities visible and ask rather than smoothing over them.

## 5. Adopt, keeping what it replaces

Ensure the replaced summary stays recoverable (git history, append-only log, or backup copy) before overwriting.

Rewrite TODO.md whole from the record (under project-docs, edit DIRECTION.md open items and unbuilt ⬜ milestones in place). Each item names blocker and owner; close finished items.

```md
- [ ] {What_Would_Be_Done}: blocked on {Named_Person_Decision_Or_Condition}
```

## 6. Before publishing a repository

```bash
python "$SKILL_DIR/scripts/checks.py" .
```

`$SKILL_DIR` is this skill's directory (Claude Code: Base directory for this skill); `.` is the target repo. Checks:
- Inside baseball: org-only refs, private repo names, unshipped rule numbers or citations, local paths.
- Repo state: uncommitted work, ignored files, stashes, unpushed or upstreamless branches, detached HEAD.
- Skill health: SKILL.md length vs ~19,900-char surviving prefix, frontmatter validity, name matching folder.
- Credit and licence travel: LICENSE and attribution survive the documented install path.

UNMEASURED means unmeasured, never clean. Each verdict names scope exclusions (non-markdown files, fenced blocks, archival folders, remote) and "partly blind" gaps. Exit codes reflect measurement, not findings: 0 complete, 1 incomplete/partly blind, 2 script failed. Act on findings or dismiss with a stated reason.

On publish, also run each README install command from an empty directory, confirm every named file exists, and reread README limits against this session's record entry.
