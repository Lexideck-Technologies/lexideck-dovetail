---
name: project-docs
description: >-
  Use when starting work in a named project or changing its README, AGENTS,
  DIRECTION, MILESTONES, SPEC, or linked development documents. Read the
  project's AGENTS.md first, follow its document links, and keep each document
  in its assigned role.
---

# Project documents

Use this skill for project work and project documentation. Always start with the project's `AGENTS.md`. A hook in your setup may inject that file at the start of a session, and Claude Code may also load a subdirectory `AGENTS.md` when it reads files in that folder. If neither has visibly supplied it, read the file directly with the Read tool. Do not start with `DIRECTION.md`, the README, or source code. A hook does not replace source inspection or following the document map.

## Start with the project map

1. Resolve the project directory from the user's path, name, or the current working directory.
2. Read that project's `AGENTS.md` first, before its README, milestones, code, or other project files. If it is missing, read the nearest parent `AGENTS.md`, then locate the authoritative project documents and report the gap.
3. Next read `DIRECTION.md` for the current destination and its final **Latest handoff** section for the previous session's state and next step.
4. Then follow the relevant links from `AGENTS.md` and `DIRECTION.md` to the sources that govern the requested work. Read only the relevant branches, then inspect the implementation for claims that need code evidence.
5. Follow references between documents. Treat each linked document as a maintained source with one role, not as a duplicate summary.

## Keep the documents in these roles

| Document | Keep here |
| --- | --- |
| `AGENTS.md` | Project purpose, general shape, and a table of contents for development documents. Add only short cross-cutting rules or a few essential script names. |
| `README.md` | What the project does and what people can use today. For user-facing software, write plain descriptions of built features. Find features from the ✅ milestones in `MILESTONES.md`, then check the relevant code. Link the development documents by name. Keep implementation detail, open plans, failed attempts, blockers, and process commentary out. |
| `DIRECTION.md` | Current destination, near-term choices, proposals, and deferred work. Let it change with the conversation and development. End with a short `Latest handoff` section. Replace that section at the end of each project work session with the current state, decisions, and next step; do not turn it into a chronological diary or maintain a competing session handoff elsewhere. Detailed implementation plans may live in linked documents. Recheck direction with the user when it may have drifted or a material choice is still open. Under project-dev, it also says which stages apply and which one is open. |
| `MILESTONES.md` | The pre-registered set of expected milestones, written up front, and the record of which are achieved. Each milestone is a feature or deliverable with a box: ⬜ for expected, ✅ only for work that is built and checked, with concise evidence under it (files, tests, record paths, and the commit once one exists), and ➖ for dropped. Keep the feature as the line and describe what it does once built. Do not use milestones for defeated blockers, stale handoffs, or a list of tests without a delivered capability. |
| `SPEC.md` | The technical target: architecture and stack, behavior contracts, feature-to-code mappings, interface principles, constraints, and requirements needed to build or revise the system. Label proposals separately from implemented behavior. |

## With project-dev

The two skills split one job. `project-dev` decides when a stage is done and how it is judged; this skill keeps the documents the stages write. project-dev's stage table says which document each stage writes and which box it closes. Keep stage rules there and document rules here; neither restates the other.

## Make updates follow the edges

- Put a newly discussed feature or interface proposal in `DIRECTION.md`; put its technical contract in `SPEC.md` only when it is sufficiently defined. Do not create another top-level planning document when an established direction document fits.
- When a project's docs are set up, write `MILESTONES.md` with every expected milestone as ⬜, grouped by stage. Under project-dev the groups are its four stages, Map, Docs, Build and Test, each ending in its panel box. This is the pre-registered set: it states up front what done means.
- Update `MILESTONES.md` as the work goes, not at the end. Turn a box to ✅ only when the feature exists and its check has passed, and add the evidence in the same edit. A newly agreed milestone is added as ⬜ with the date it was added; a dropped one stays, its box turned to ➖ with the date and the reason, so anything counting boxes reads it as neither open nor done, and the pre-registered set is never silently rewritten. Distinguish source implementation, deployment, and user acceptance when those differ.
- When implementation changes, update `SPEC.md` to match the actual contract.
- Update `README.md` only from ✅ milestones and code. Keep each sentence understandable without project-internal vocabulary.
- Keep `AGENTS.md` short enough that a fresh read points quickly to the right document. Add links to existing documents rather than copying their full content.
- At the end of project work, update the `Latest handoff` section at the bottom of `DIRECTION.md`. Preserve the current destination and unresolved decisions above it; replace only the prior handoff so the next session can resume quickly. When `upsum` closes the session, it writes this handoff and keeps the session's entry in its append-only record (`.upsum/RECORD.md`, linked from `AGENTS.md`). That record is a log, not a competing handoff.
- Check links and headings affected by edits. Do not rewrite unrelated history or erase evidence; move useful detail to its proper document when it no longer belongs in the current map.

## Report

Name the files changed, the claims checked against source, the proposals that remain unbuilt, and any verification not performed. Do not describe a source-only change as deployed or accepted.

## Lineage

Written by Matthew Murphy (Lexideck Technologies) with Claude, 2026.
