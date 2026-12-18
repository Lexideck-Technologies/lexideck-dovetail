---
name: upsum
description: "Keep a record a later reader can pick up: append what happened to a growing log, hold the items that must not fade at full precision, re-derive a fixed-budget summary whose detail fades with age, check it against the log, and keep the version it replaces. Use when the user asks to upsum, close or hand off a session, or when a workflow calls for compacting a running record, archive or memory. Not for sessions where nothing changed. UPdate and SUMmarize."
---

# Upsum

Two layers. The **record** grows and is never edited. The **summary** keeps a fixed size and loses detail with age. The reader may be a person, another agent, or the same agent after its context is gone; the method is the same.

**When it runs:** when asked, or when another workflow calls for it. Do not run it on every session: a close on throwaway sessions is a cost with nothing to keep. If work happened and nobody asked, offer it in one line.

## Where things live

| Default path | Lifetime |
|---|---|
| `.upsum/RECORD.md` | append-only, never edited |
| `.upsum/SUMMARY.md` | rewritten whole, fixed budget |
| `TODO.md` | rewritten whole, repo root, human-visible |

A workflow that keeps its record elsewhere names its own paths and budget; follow it. If a repository already uses different paths, follow the repository. Do not create a second convention beside an existing one.

**In a project kept by `project-docs`**, the documents are where detail lives after the summary lets it go:

- the summary is `DIRECTION.md`'s **Latest handoff**, replaced each session;
- held items already have homes: decided contracts in `SPEC.md`, built features in `MILESTONES.md`, decided choices and open work in `DIRECTION.md`. The summary points to them rather than restating them, and step 4 checks that each one is in its document;
- open items go to `DIRECTION.md` and unbuilt ⬜ milestones, not a separate `TODO.md`;
- the record stays `.upsum/RECORD.md`, linked from the project's `AGENTS.md`.

## 1. Append to the record

One entry per session, appended and dated. Nothing above it is edited: an append-only file is the only kind whose history you can trust without reading a diff.

```md
## {ISO_Date} · {Short_Phrase_Naming_The_Session}

**Did**: {What_Changed_In_Files_Outputs_Or_State_Not_What_Was_Discussed}
**Learned**: {What_Is_Now_Known_That_Was_Not_Known_Before}
**Decided**: {Decision_Who_Made_It_And_Why}
**Left**: {What_Was_Deliberately_Not_Done_And_Why}
```

- **Write Did from the artifacts**: the diff, the files, the outputs. A session that discussed a great deal and changed three files did three things. Record the work, not the conversation; a long session can be one line.
- **Keep footing visible.** Where it is not plain, mark a claim as observed (seen in a file, output or diff), reported (someone said so; name them) or inferred (your reading). Rewriting strips hedges and attribution first, so they have to be written down to survive.
- **Fill Left every time.** A thing not done for a reason is different from a thing forgotten, and only the record can tell them apart. Give the reason, not an apology: "Not done because the owner gates it" is complete; "ran out of time" is not.
- **If nothing changed, stop.** Write no entry that records only that a session happened.

## 2. Hold what must not fade

Some items keep full precision in the summary whatever their age:

- definitions the work depends on;
- decisions, with who made them and why;
- corrections: state what is now true and name what it replaces;
- commitments, constraints and prohibitions;
- open items that still bind.

The entry around one of these may shrink to a label; the item does not. If the held items alone exceed the budget, say so and keep them. Never cut one to fit.

## 3. Re-derive the summary at descending resolution

Rewrite the summary whole, from the *entire* current record, under a fixed budget: 250 words unless the workflow sets another, in words or bytes. Where a record already holds compressed history in place of its originals, that compressed text is the record for its span; retrieve an original only to check a detail.

The budget is a target with slack. A hundred characters either way is fine; do not trim a good sentence to hit a number. Do not let the budget grow *because the record did*: a summary allowed to grow becomes a second record.

**Resolution is allocated by recency.** The newest entry keeps nearly all its detail; the oldest collapse toward a label. An entry ages by losing resolution, never by being dropped:

```
oldest   {Whole_Stretch_Of_Work_Collapsed_To_Its_Label}
  ⋮      {Compressed_To_Its_Outcome_Only}
  ⋮      {Kept_In_Brief_With_Its_One_Distinguishing_Detail}
newest   {Near_Full_Detail_Lightly_Trimmed_Of_Redundancy}
```

Every session the old end shrinks a little and frees the room the new end needs, so the budget holds by construction. Find each entry's actual date first; file order may run either way. The newest pass is a *trim*, not a rewrite: an entry summarized down to its topic has lost what made it worth keeping.

## 4. Check before adopting

Compare the candidate summary with the record, item by item:

- every held item from step 2 is present, at full precision;
- the latest correction wins, and nothing it replaced is restated as current;
- no fact, date, name, number or degree of certainty appears that the record does not hold;
- attributions and hedges survive: who said it, and how sure;
- the newest entry is near full detail.

If coverage is incomplete, or an ambiguity cannot be settled from the record, keep the gap visible and ask. A smooth summary over a gap is worse than a rough one that shows it.

## 5. Adopt, keeping what it replaces

Before overwriting the summary, make sure the version it replaces can be recovered: git history or an append-only log does this; otherwise save a copy first. Then write the new summary.

Rewrite `TODO.md` whole from the record. In a project kept by `project-docs`, edit the open items in `DIRECTION.md` and the unbuilt ⬜ milestones in place instead, under that skill's rules. Every `TODO.md` item states what it is blocked on and who can unblock it, because an item with no owner and no blocker is a wish. Close what is done.

```md
- [ ] {What_Would_Be_Done}: blocked on {Named_Person_Decision_Or_Condition}
```

## 6. Before publishing a repository

```bash
python "$SKILL_DIR/scripts/checks.py" .
```

`$SKILL_DIR` is this skill's directory (Claude Code names it as **Base directory for this skill** when the skill loads); the trailing `.` is the repository being checked. Four checks:

- **Inside baseball**: references that resolve only inside one organisation, such as a private repository by name, a rule number in a document the reader lacks, a local path, or a citation whose target does not ship.
- **Repo state**: uncommitted work, ignored files git will not keep, stashes, branches unpushed or with no upstream, a detached HEAD.
- **Skill health**: `SKILL.md` file length against the ~19,900-character surviving prefix, frontmatter validity, `name` matching its directory.
- **Credit and licence travel**: whether `LICENSE` and attribution survive the documented install path.

The script reports `UNMEASURED` for anything it could not measure, never `clean`. Each verdict line names what the check leaves out by design (non-markdown files, fenced blocks, archival folders, the remote) and, after "partly blind", what it needed and could not see. Its exit code follows measurement, not findings: `0` every check ran and saw everything in its scope, `1` at least one check could not run or ran partly blind, `2` the script failed. Act on each finding or dismiss it with a stated reason; a finding dismissed silently comes back.

If the session publishes, also: run each README install command from an empty directory; check that every file the README or a manifest names exists; reread the README's limits section against this session's record entry.
