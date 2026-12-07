# License

This file licenses the material in this repository that sits outside `skills/`:

- the root files: `README.md`, `AGENTS.md`, `RELEASE-NOTES.md`, this file, and
  the repository configuration (`.github/`, `.gitattributes`, `.gitignore`,
  `.version-bump.json`);
- the plugin manifests under `.claude-plugin/` (the links under `.agents/skills/`
  point into `skills/` and take each skill's licence);
- `assets/` and `scripts/`;
- the hooks under `hooks/`, except `hooks/run-hook.cmd`;
- the parts of `docs/` that do not document a single skill: `docs/provenance.md`,
  `docs/release-integrity.md` and `docs/evidence-first/`.

That material is licensed under **Creative Commons Attribution 4.0
International (CC BY 4.0)**:
https://creativecommons.org/licenses/by/4.0/

(c) OpenCnid Labs. Lexideck Dovetail additions (c) Matthew Murphy, Lexideck Technologies.

**`docs/<skill>/` carries the licence of `skills/<skill>/`.** The research,
probes and records in `docs/<skill>/` document that skill and are licensed
with it. A copy of a skill under `docs/self-play/vendor/<skill>/` carries that
skill's licence too.

**`hooks/run-hook.cmd` is MIT.** Its code is obra/superpowers'
`hooks/run-hook.cmd` (https://github.com/obra/superpowers), Copyright (c) 2025
Jesse Vincent, with its comments rewritten. The full MIT notice is at the head
of the file. CC BY 4.0 does not apply to it.

## What this license does not cover

**The skills under `skills/` carry their own licenses**, each in its own
directory, and nothing in this file relicenses any of them. That placement is
deliberate rather than tidy: `scripts/install.sh` copies a skill directory and
nothing above it, so a skill leaning on this file would ship with no license at
all. Check the license in the directory you are actually using — they are not
all the same. `better-skill-creator` is Apache-2.0 and carries a `NOTICE`
beside it that travels with the skill.

Until `0.3.0` this section said the repository contained no skill text of its
own, because every skill was then a git submodule pinned to its own repository.
That stopped being true when the skills moved in here. `docs/provenance.md`
records where each one came from and the commit it arrived at.

The **prompt-engineering toolkit and the hypershot technique** are the work of
Matthew Murphy (https://github.com/gusthemole), published as the Lexideck prompt
engineering curriculum. The **SPARK axes** are from arXiv:2508.01581. The
**Claude Code mechanics** these skills describe are Anthropic, PBC product
behaviour, documented at https://code.claude.com/docs.

This project is not affiliated with, endorsed by, or supported by Anthropic.