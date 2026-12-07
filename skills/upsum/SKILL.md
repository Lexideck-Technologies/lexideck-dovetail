---
name: upsum
description: "Keep a record a later reader can pick up: append what happened to a growing log, hold the items that must not fade at full precision, re-derive a fixed-budget summary whose detail fades with age, check it against the log, and keep the version it replaces. Use when the user asks to upsum, close or hand off a session, or when a workflow calls for compacting a running record, archive or memory. Not for sessions where nothing changed. UPdate and SUMmarize."
---

# Upsum

> A session ends whether or not anyone writes it down. This decides which parts survive.

Two layers, and they are opposites. The **record** grows and never forgets. The **summary** stays the same size and forgets on purpose. Running them together keeps a body of work from becoming either a swamp or a slogan. The reader may be a person next week, another agent tomorrow, or the same agent after its context is gone; the method does not change.

**When it runs:** when asked, or when another workflow calls for it. It does not run on every session: a close that volunteered itself on throwaway sessions would become the tax it exists to prevent. If work happened and nobody asked, offer it in one line.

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

Under `project-dev`, a stage that closes is a session worth upsumming: its panel outcome and fixes go in the entry, and its evidence paths go beside the milestone.

## 1. Append to the record

One entry per session, appended and dated. Nothing above it is edited: an append-only file is the only kind whose history you can trust without reading a diff.

```md
## {ISO_Date} · {Short_Phrase_Naming_The_Session}

**Did**: {What_Changed_In_Files_Outputs_Or_State_Not_What_Was_Discussed}
**Learned**: {What_Is_Now_Known_That_Was_Not_Known_Before}
**Decided**: {Decision_Who_Made_It_And_Why}
**Left**: {What_Was_Deliberately_Not_Done_And_Why}
```

- **Write Did from the artifacts**: the diff, the files, the outputs. A session that discussed a great deal and changed three files did three things. Conflating intent with change is how a record starts lying, and it lies in the flattering direction.
- **Keep footing visible.** Where it is not plain, mark a claim as observed (seen in a file, output or diff), reported (someone said so; name them) or inferred (your reading). Rewriting strips hedges and attribution first, so they have to be written down to survive.
- **Left is the slot people skip** and the one a later reader needs most. A thing not done for a reason is different from a thing forgotten, and only the record can tell them apart.
- **If nothing changed, stop.** An entry recording only that a session happened is noise in a file whose value is that it holds signal.

## 2. Hold what must not fade

Some items keep full precision in the summary whatever their age:

- definitions the work depends on;
- decisions, with who made them and why;
- corrections: state what is now true and name what it replaces;
- commitments, constraints and prohibitions;
- open items that still bind.

The entry around one of these may shrink to a label; the item does not. These are what summaries drop first, because they rarely exist anywhere else: a spec lives in the code, a rule often lives only in the record. If the held items alone exceed the budget, say so and keep them. Never cut one to fit.

## 3. Re-derive the summary at descending resolution

Rewrite the summary whole, from the *entire* current record, under a fixed budget: 250 words unless the workflow sets another, in words or bytes. Where a record already holds compressed history in place of its originals, that compressed text is the record for its span; retrieve an original only to check a detail.

The budget is a target with slack. A hundred characters either way is fine, and trimming a good sentence to hit a number is worse than the number. What must not happen is the budget growing *because the record did*: a summary allowed to grow becomes a second record, and nobody reads two.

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

Rewrite `TODO.md` whole from the record. Every item states what it is blocked on and who can unblock it, because an item with no owner and no blocker is a wish. Close what is done.

```md
- [ ] {What_Would_Be_Done}: blocked on {Named_Person_Decision_Or_Condition}
```

## 6. Before publishing a repository

```bash
python "$SKILL_DIR/scripts/checks.py" .
```

`$SKILL_DIR` is this skill's directory (Claude Code names it as **Base directory for this skill** when the skill loads); the trailing `.` is the repository being checked. Four checks, each written after the defect it looks for had shipped:

- **Inside baseball**: references that resolve only inside one organisation, such as a private repository by name, a rule number in a document the reader lacks, a local path, or a citation whose target does not ship.
- **Repo state**: uncommitted work, unpushed branches, installed copies drifted from their source.
- **Skill health**: `SKILL.md` body length against the ~19,900-character surviving prefix, frontmatter validity, `name` matching its directory.
- **Credit and licence travel**: whether `LICENSE` and attribution survive the documented install path.

The script reports `UNMEASURED` for anything it could not measure, never `clean`. Its exit code follows measurement, not findings: `0` every check ran, `1` at least one could not, `2` the script failed. Findings are yours to act on or dismiss; dismissing one silently is how it comes back.

If the session publishes, also check that the install path works from a clean directory, that the repository carries what it says it carries, and that its limits section is still true.

## Failure modes

- **Summarizing the conversation instead of the work.** A long, interesting session can be correctly recorded as one line.
- **Letting the summary grow.** Then it is a worse copy of the record.
- **Letting a held item fade.** A correction compressed with its neighbours turns back into the error it corrected.
- **Smoothing a gap.** Confidence the record does not hold is invented, however fluent.
- **Running the checks and narrating the output.** Findings are for acting on.
- **Writing Left as an apology.** "Not done because the owner gates it" is complete; "ran out of time" is not.

## Lineage

The concept is Matthew Murphy's, from Lexideck's working practice: append everything, then summarize at a resolution that decays with age, so the word count stays honest. OpenCnid Labs wired it into a skill and wrote the checks ([OpenCnid/upsum](https://github.com/OpenCnid/upsum), now part of Dovetail). Lexideck Dovetail 0.5.1 generalized it to any record a later reader picks up, adding the held items, footing marks and the check before adopting; the evidence behind those additions is in `docs/upsum/evidence.md`.
