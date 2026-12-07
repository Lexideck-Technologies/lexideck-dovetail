# Provenance

Until 0.3.0 each skill here was a git submodule pinned to a commit in its
own repository. The monorepo move copied the skill directories in and
removed the submodules, so this table is where the history went: each
source repository remains the archive of its own past, at the commit its
content arrived from.

Research that is about a skill rather than part of it landed in
`docs/<name>/` at the same time.

| skill | source repository | final commit |
|---|---|---|
| `prompt-engineering` | https://github.com/OpenCnid/prompt-engineering | `dd05db7a93276660c2c70e7f35eaa014731d59ad` |
| `hypershot-protocol` | https://github.com/OpenCnid/hypershot-protocol | `3793e2cb2390bcc42b5861e4eeb1a28f9abc8b87` |
| `subagent-composition` | https://github.com/OpenCnid/subagent-composition | `ea778ec3b008e4eb9abf2c3e2b17398ffa751c0b` |
| `judge-composition` | https://github.com/OpenCnid/judge-composition | `9f72bd89cd1c4069488fc2f05ab711d086b32e17` |
| `self-play` | https://github.com/OpenCnid/self-play | `492a29c7938e578061d9c8f2660a18c59a9c2ecd` |
| `better-skill-creator` | https://github.com/OpenCnid/better-skill-creator | `9cd7326eb792fc3cc7b44712e84a567acf2b29ea` |
| `upsum` | https://github.com/OpenCnid/upsum | `c70c2761181838f92323fef888c5226525bc4b89` |
| `spark-steering` | https://github.com/OpenCnid/spark-steering | `d00a82ce8687e884ab99d15782a9670914463144` |

## Lexideck Dovetail

Cloned from https://github.com/cnidrs/dovetail (whose manifests name https://github.com/OpenCnid/dovetail as homepage) at commit
`356c096a21f1eed35659fea577c10f51d2970c13` (4 September 2026), on 6 December 2026.

| skill or part | origin |
|---|---|
| `project-dev`, `project-docs` | written for this fork by Matthew Murphy (Lexideck Technologies) with Claude, adapted from his own working copies, with names, paths and private context removed |
| `judge-composition` additions | headless seats (`scripts/seat_run.py`), `evidence` and `changes` fields, verdict filter (`scripts/verdict_filter.py`); listed in `skills/judge-composition/CREDITS.md` |
| `upsum` (0.5.1) | concept by Matthew Murphy (credited in the archived OpenCnid/upsum README); generalized in this fork with held items, footing marks, a check before adopting and the project-docs mapping; evidence in `docs/upsum/evidence.md` |
| `hooks/` | `run-hook.cmd` restored from this repository's `0.3.x` history; the rest new in this fork |
