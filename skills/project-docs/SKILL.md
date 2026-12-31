---
name: project-docs
description: >-
  Use when starting work in a named project or changing its README, AGENTS,
  DIRECTION, MILESTONES, SPEC, or linked development documents. Read the
  project's AGENTS.md first, follow its document links, and keep each document
  in its assigned role.
---

# Project documents

Always start with the project's AGENTS.md (even if a hook injects it or Claude Code auto-loads subdirectory files, verify it is visible or read it directly). Do not start with DIRECTION.md, README.md, or code.

## Start with the project map

1. Resolve the project directory from path, name, or cwd.
2. Read its AGENTS.md first (if missing, read nearest parent AGENTS.md, locate authoritative docs, report gap).
3. Read DIRECTION.md for destination and its final Latest handoff section.
4. Follow relevant links from AGENTS.md and DIRECTION.md; inspect code for claims needing code evidence.
5. Treat each linked document as one maintained source, not a duplicate summary.

## Keep the documents in these roles

| Document | Keep here |
| --- | --- |
| AGENTS.md | Purpose, shape, TOC of dev docs, short cross-cutting rules, key script names. |
| README.md | What it does and is usable today, plain language from ✅ milestones verified in code; link dev docs by name; no internals, plans, failed attempts, blockers, or process notes. |
| DIRECTION.md | Current destination, near-term choices, proposals, deferred work. Ends with Latest handoff (replaced each session; not a diary, no competing handoff elsewhere). Under project-dev, note applicable and open stages. |
| MILESTONES.md | Pre-registered expected set with boxes: ⬜ expected, ✅ built and checked (with files, tests, record paths, commit), ➖ dropped (date and reason). Keep feature lines concrete; no defeated blockers, stale handoffs, or bare test lists. |
| SPEC.md | Technical target: architecture, stack, behavior contracts, feature-to-code map, interface principles, constraints. Label proposals separately from implemented behavior. |

## With project-dev

`project-dev` sets stage completion and judging; this skill keeps the documents those stages write. Neither restates the other.

On any new `project-docs` first run or initial project docs setup, activate both `project-docs` and `project-dev` together by default: create `project-dev.json` beside `AGENTS.md`, pre-register the four `⬜` stage-panel boxes (`Map`, `Docs`, `Build`, `Test`) in `MILESTONES.md`, note applicable and open stages in `DIRECTION.md`, and run Stage 3 `SPEC.md`-to-code reachability checks before marking modules `✅` or running Stage 4 benchmarks.

## Make updates follow the edges

- Put new proposals in DIRECTION.md; promote to SPEC.md only once defined. Avoid extra top-level planning docs when DIRECTION.md fits.
- At docs setup, activate `project-dev` alongside `project-docs` by default: create `project-dev.json` beside `AGENTS.md`, pre-register every expected milestone in `MILESTONES.md` as `⬜` grouped by stage (`Map`, `Docs`, `Build`, `Test`), and record applicable and open stages in `DIRECTION.md`.
- Before turning a module milestone `✅` or running Stage 4 benchmarks, verify Stage 3 `SPEC.md`-to-code reachability with a mock-free live boundary round-trip (every advertised tool or module callable from the live schema/runtime without 400..500 errors, not just isolated unit mocks) and real-artifact inspection when operating on real data. Avoid hardcoded markdown test-count ceremony checks; verify real link resolution and source accuracy instead.
- Update MILESTONES.md continuously under the empty-first invariant: always add each newly agreed milestone empty as a dated ⬜ box as soon as it arrives; turn it ✅ only when built, checked, and evidenced in the same edit; mark dropped items ➖ with date and reason rather than deleting. Distinguish source implementation, deployment, and user acceptance.
- When any project document exceeds 100 lines, include a compact top Contents list for fast navigation.
- Update SPEC.md when implementation changes.
- Update README.md only from ✅ milestones and code, without internal jargon.
- Keep AGENTS.md concise and link-driven rather than copying doc content.
- At session end, replace Latest handoff in DIRECTION.md (keep destination and open decisions above). When upsum closes the session, it writes Latest handoff and appends `.upsum/RECORD.md` (linked from AGENTS.md), which is a log, not a competing handoff.
- Check affected links and headings; keep history and evidence intact, moving detail to its proper document.

## Report

Name files changed, claims checked against source, unbuilt proposals, and unperformed verification. Do not call source-only changes deployed or accepted. Report pure unit checks, mock-free live boundary checks, and real-data runs separately rather than one blended green count.
