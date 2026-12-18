# Provenance

Contents:
- [Lexideck Dovetail](#lexideck-dovetail): the fork point and what this fork added
- [self-play `vendor/` pins](#self-play-vendor-pins-upstream-history): upstream history of the frozen copies
  - [Drift note, `subagent-composition`](#drift-note--subagent-composition--resolved-2026-07-31)
  - [Pin note, the refresh policy](#pin-note--the-copies-are-refreshed-and-the-policy-changed-to-say-so)

Until 0.3.0 each skill here was a git submodule pinned to a commit in its
own repository. The monorepo move copied the skill directories in and
removed the submodules, so this table is where the history went: each
source repository remains the archive of its own past, at the commit its
content arrived from.

Research that is about a skill rather than part of it landed in
`docs/<name>/` at the same time.

| skill | source repository | final commit |
|---|---|---|
| `prompt-engineering` | https://github.com/cnidrs/prompt-engineering | `dd05db7a93276660c2c70e7f35eaa014731d59ad` |
| `hypershot-protocol` | https://github.com/cnidrs/hypershot-protocol | `3793e2cb2390bcc42b5861e4eeb1a28f9abc8b87` |
| `subagent-composition` | https://github.com/cnidrs/subagent-composition | `ea778ec3b008e4eb9abf2c3e2b17398ffa751c0b` |
| `judge-composition` | https://github.com/cnidrs/judge-composition | `9f72bd89cd1c4069488fc2f05ab711d086b32e17` |
| `self-play` | https://github.com/cnidrs/self-play | `492a29c7938e578061d9c8f2660a18c59a9c2ecd` |
| `better-skill-creator` | https://github.com/cnidrs/better-skill-creator | `9cd7326eb792fc3cc7b44712e84a567acf2b29ea` |
| `upsum` | https://github.com/cnidrs/upsum | `c70c2761181838f92323fef888c5226525bc4b89` |
| `spark-steering` | https://github.com/cnidrs/spark-steering | `d00a82ce8687e884ab99d15782a9670914463144` |

## Lexideck Dovetail

Cloned from https://github.com/cnidrs/dovetail (whose manifests name OpenCnid/dovetail, the account's former name, as homepage) at commit
`356c096a21f1eed35659fea577c10f51d2970c13` (4 September 2026), on 6 December 2026.

| skill or part | origin |
|---|---|
| `project-dev`, `project-docs` | written for this fork by Matthew Murphy (Lexideck Technologies) with Claude, adapted from his own working copies, with names, paths and private context removed |
| `judge-composition` additions | headless seats (`scripts/seat_run.py`), `evidence`, `changes` and `potential` fields, verdict filter (`scripts/verdict_filter.py`), the frame section, the parameter sheet, the J2 counter-case and the `rests_on` field; listed in `skills/judge-composition/CREDITS.md` |
| `upsum` (0.5.1) | concept by Matthew Murphy (credited in the archived cnidrs/upsum README); generalized in this fork with held items, footing marks, a check before adopting and the project-docs mapping; evidence in `docs/upsum/evidence.md` |
| `hooks/` | `run-hook.cmd`: code from obra/superpowers `hooks/run-hook.cmd` (https://github.com/obra/superpowers, commit `31bbbe2dbb6ea718c410f1d858c7fdffb12ea678`), MIT, Copyright (c) 2025 Jesse Vincent, with comments rewritten in upstream Dovetail (`ef5440c`) and restored here from Dovetail's `0.3.x` history; the MIT notice was added at its head on 7 December 2026. The rest of `hooks/` is new in this fork |
| `better-skill-creator` `eval-viewer/viewer.html`, `assets/eval_review.html`, `scripts/generate_report.py` | low-vision palette (charcoal page background, 78% grey, dark panels with light text): the viewer in `f329b5e`, 6 December 2026, then charcoal and the other two pages on 10 December 2026; marked in each file. Apache-2.0, as the rest of the skill |
| `spark-steering` | `CREDITS.md` and a pointer to it at the end of `SKILL.md` (`87012ac`, 0.5.4); `references/steer-3-costs.md` names its source file without a local folder (`0ffd576`, 0.5.5); listed in `skills/spark-steering/CREDITS.md` |
| `hypershot-protocol` | `CREDITS.md`, crediting the technique to Matthew Murphy, and a "What this license does not cover" section in `LICENSE.md` (7 December 2026); `SKILL.md` edited 18 December 2026 (Rule E, fill test and others), listed in `skills/hypershot-protocol/CREDITS.md` |
| `prompt-engineering` | `CREDITS.md`, holding the former `## Lineage` section, and `SKILL.md` edits of 18 December 2026, listed there; departures in `docs/prompt-engineering/DEVIATIONS.md` |
| `self-play` | `LICENSE.md` and `docs/self-play/records/INDEX.md` (until 18 December 2026, `references/README.md`, where the mirrors then sat) name the mirrors' origin, cnidrs/trellis at `07bd7441e832aaa582a6d93e374c2e2334729830` (MIT, Copyright (c) 2026 OpenCnid), and the recorded blob SHA for `COMPLEXITY_CONVOCATION_VALIDATION.md` is corrected (7 December 2026); the `## Ground` block sends a held expectation to the run's pre-registration and no longer cites `spark-steering`, with the dependency count and `docs/self-play/docs/DEPENDENCIES.md` updated to match (18 December 2026) |
| `judge-composition` | `LICENSE.md` and `references/records/README.md` name the mirrors' origin, cnidrs/trellis at `65fdb1f6b7c40fd3702ec60cf7f75cdcae9087e6` and `07bd7441e832aaa582a6d93e374c2e2334729830` (MIT, Copyright (c) 2026 OpenCnid); three mirrors edited to remove references to an unpublished framework; `SKILL.md` frontmatter made valid YAML and the body tightened to under 19,900 characters (7 December 2026) |

## self-play `vendor/` pins (upstream history)

Moved from `docs/self-play/docs/DEPENDENCIES.md`. Upstream refreshed the copies
under `docs/self-play/vendor/` to track their sources. In this repository they
are frozen at cnidrs/self-play `492a29c` and are not regenerated. "The table
above" below means the Pins table in `docs/self-play/docs/DEPENDENCIES.md`.

Quoted as it stood in `docs/self-play/docs/DEPENDENCIES.md`; none of it applies here.

> **Refreshed 2026-08-01, and two things were wrong before it.** The
> `judge-composition` and `subagent-composition` copies were stale — both skills
> had been rewritten the same day and the pins still described the previous bodies.
> And **five of the six recorded hashes did not verify on a fresh clone**: they had
> been computed against CRLF working copies on Windows, while `.gitattributes`
> (`eol=lf`) checks the files out as LF everywhere, so `sha256sum` on a clean
> checkout produced six different digests and the manifest's own verify instruction
> failed. Every hash above is now over LF content and checks out on any platform.
>
> The vendored copies are derived artifacts. On any divergence the source
> repository named in the last column wins and the copy here is regenerated —
> never the reverse.
>
> #### Drift note — `subagent-composition` — **RESOLVED 2026-07-31**
>
> The published repository carried a 13,548-byte `SKILL.md` at commit `06ad525`,
> behind the copy vendored here: it predated the § *The disproving arm* section.
>
> **Upstream is now level.** The content was ported and merged as
> [OpenCnid/subagent-composition#1](https://github.com/OpenCnid/subagent-composition/pull/1),
> and `main` carries it at `c5ab4fa`. The repair went to the source rather than to
> this copy, which is the direction the rule requires.
>
> *This note previously warned that the vendored copy was CRLF while upstream
> normalises to LF, so the recorded SHA-256 would not match a fresh clone and
> readers should compare content rather than digests.* **That is fixed rather than
> still true.** Every vendored copy is LF, matching what `.gitattributes` checks
> out on any platform, and the digests in `docs/self-play/vendor/HASHES.txt` now verify with
> `sha256sum -c` on a clean checkout anywhere.
>
> #### Pin note — the copies are refreshed, and the policy changed to say so
>
> **Superseded 2026-08-01, at owner instruction.** This section previously read:
>
> > **This is not regenerated here on purpose.** The maintained install path is
> > [OpenCnid/dovetail](https://github.com/OpenCnid/dovetail), which pins the
> > current skill as a submodule; the copies under `vendor/` are the record of what
> > this skill was built and tested against, and rewriting that record to look
> > current would defeat its only job.
>
> That reading is retired. It also contradicted the upstream `AGENTS.md` (now [`docs/self-play/UPSTREAM-AGENTS.md`](self-play/UPSTREAM-AGENTS.md)), which
> states the rule the other way — vendored copies are derived, and on drift the
> source wins and the copy is regenerated. Two rules in one repository pointing
> opposite ways is worse than either rule alone, and the one that survives is the
> one the rest of the house follows.
>
> **The copies under `vendor/` now track their sources.** They are a convenience
> snapshot so a reader can see what each named dependency says without installing
> it — not an authority, and not a historical record. What this skill was built and
> tested against is recorded where evidence belongs: in
> [`FINDINGS.md`](self-play/docs/FINDINGS.md) and [`VALIDATION.md`](self-play/docs/VALIDATION.md), with commits
> and addresses, which is a better record than a frozen file copy because it says
> *when* and *what changed*.
>
> Regenerate with the source repositories checked out beside this one, then rerun
> `sha256sum` and update the table above and `docs/self-play/vendor/HASHES.txt` together.
