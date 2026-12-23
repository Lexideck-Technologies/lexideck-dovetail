# AGENTS.md

> Rules for AI agents working in this repository. Humans: the
> [README](README.md). Index of `docs/`: [docs/README.md](docs/README.md).
> Reasons and history behind these rules: [docs/repo-history.md](docs/repo-history.md).
> Credits: [docs/provenance.md](docs/provenance.md).

## What this repo is

The source of ten skills (`skills/`), the plugin manifest (`.claude-plugin/`),
the pack-wide hooks (`hooks/`), and the scripts that install and test them
(`scripts/`). Lexideck Dovetail is a fork of cnidrs/dovetail at `356c096`.

## Edit skills here; never edit a mirror

- **Edit skills in `skills/`.** There are no submodules, pins, `vendor/`
  checkouts or sync steps.
- **Never edit a mirror.** A mirror is a byte-pinned copy whose SHA is recorded
  in a file beside it. Before editing a file under `skills/*/references/` or
  `docs/`, look for its SHA in its folder's or parent folder's `README.md`,
  `CONTENTS.md`, `INDEX.md` or `HASHES.txt` (today: the judge-composition
  records under `skills/judge-composition/references/`,
  `docs/self-play/records/` and `docs/self-play/vendor/`). If one is recorded, leave the file as it is,
  including internal links that point at the originating layout: a repair
  breaks the recorded SHA. `docs/self-play/vendor/` is a frozen snapshot of
  cnidrs/self-play at `492a29c`; do not regenerate or install it either.
- **`docs/*/UPSTREAM-AGENTS.md` files are upstream records**, not instructions
  for this repository.

## Codex

- `.agents/skills/` holds one symlink per skill into `skills/<name>/`. Do not
  create a second editable Codex copy.
- After adding, renaming or removing a skill, update the bridge and run
  `bash scripts/test-codex-skills.sh` with the Claude checks. Where Git cannot
  materialize symlinks, run it with `--installer-only`.
- `spark-steering` is manual-only: `$spark-steering` in Codex (its
  `agents/openai.yaml` disables implicit invocation) and typed
  `/lexideck-dovetail:spark-steering` in Claude Code. `upsum` is not manual-only
  on either host.

## The authoring gate

A session that writes bytes which will enter a model's context as instruction
(a skill body, a README agents read, a manifest description, a script's help
text) invokes **`prompt-engineering`** and **`hypershot-protocol`** with the
Skill tool, in that session, before its first authored byte, and authors
against them.

- Only the invocations open the gate. A commit message, a checklist tick, or a
  quote of this section does not.
- Confirm each body arrived: name a section heading from it that you can see in
  this session's context. If none is there, invoke the skill once more. If the
  body still has not arrived, stop authoring and report which skill did not
  load.
- Inside this repository a missing gate skill stops authoring. The "note it once
  and continue" clause in the subagent-composition hook and `SKILL.md` applies
  to user projects.
- Reading a copy of either skill does not open the gate; invoking an installed
  one does.

## Working here

- **A skill directory is exactly what lands in `~/.claude/skills/<name>/`.**
  Nothing else goes in it, and nothing it needs stays out. Every skill carries
  its own licence file, because `install.sh` copies the directory and nothing
  above it.
- **Research about a skill lives in `docs/<name>/`.** A `references/` link into
  `docs/` leaves the skill directory and does not survive an install: check it
  resolves, and write it as a repository link.
- **`plugin.json` has no `skills` key**; the loader discovers
  `skills/*/SKILL.md`. The `SKILLS` lists in `scripts/install.sh` and
  `scripts/test-skills.sh` must match the directories on disk.
- **Claims carry their evidence state.** Record when and on which version a
  measurement was taken. When you verify something marked unverified, replace
  the caveat with what you observed and on which version; do not delete it.
- **A skill that loads is not a skill that works.** `scripts/test-skills.sh`
  proves each body reaches the session, not that the model acts on it. Keep that
  distinction in anything you write.
- **Credit the method.** Any document that teaches the prompt-engineering
  toolkit or the hypershot technique credits Matthew Murphy. Keep the README
  credits table in step with each skill's `LICENSE` and `CREDITS.md`.
- **Before editing `skills/prompt-engineering/SKILL.md`**, read
  [docs/prompt-engineering/EDITING.md](docs/prompt-engineering/EDITING.md).

## Hooks

- **Pack-wide hooks live in `hooks/hooks.json`.** Only the plugin route loads
  them; `install.sh` installs none. A skill's own `.claude-plugin/plugin.json`
  and `hooks/` are inert when it loads as part of this plugin.
- **No hook denies a tool call or sets a permission decision, and every hook
  fails open** (any error: no output, exit 0).
- **A matcher that names a skill accepts the plugin prefix**, as in
  `^(lexideck-dovetail:)?<name>$`. A bare name never matches a plugin skill.
- The four hooks:
  - `SessionStart` (`startup|clear|compact`): `hooks/session-start` injects
    `hooks/evidence-first.md` byte for byte. Edit that text only with a new
    measurement (`docs/evidence-first/STUDY.md`).
    `LEXIDECK_DOVETAIL_EVIDENCE_FIRST=0` turns it off.
  - `PreToolUse` on `Bash|PowerShell` and `PostToolUse` on `Write|Edit`:
    `hooks/project_dev_hooks.py`, active only where a `project-dev.json` sits at
    or above the working folder or the edited file. Design:
    `docs/project-dev/hooks-design.md`.
  - `UserPromptExpansion` on `subagent-composition`: one `echo` of a literal
    JSON payload. Keep it a single static `echo`, identical to
    `skills/subagent-composition/hooks/hooks.json`; a test holds them equal.
- **Add no other `SessionStart` hook.** Its tokens are paid in every session and
  again after `/clear` and compaction. A rule only some skills need goes in
  those skills' bodies.
- The first three run through `hooks/run-hook.cmd`, which keeps its MIT notice.
- Test every hook change with `python scripts/test-hooks.py`.

## Adding a skill

1. Create `skills/<name>/` with a `SKILL.md` whose frontmatter `name` matches the
   directory, and a licence file.
2. Add the path to `SKILLS` in `scripts/install.sh` and in
   `scripts/test-skills.sh`.
3. Add a README table row that says what the skill is *for*, and its credit to
   the README credits table.
4. Run `bash scripts/test-skills.sh`. Exit 2 is not a pass: the live layer could
   not look (no `claude` on `PATH`, an unknown flag, a path converter that
   answers nothing, or no confirmation that `CLAUDE_CONFIG_DIR` reached the
   CLI). A failed `marketplace add` or `plugin install` exits 1. `--plan` prints
   the path decision and runs nothing. CI runs `--static` and
   `scripts/test-skills-paths.sh`; the live layer runs only locally.

## Releasing, branches and supply chain

- Before editing, run `git fetch origin`, verify the branch tracks `origin/main` (not a local mirror or stale commit), and branch from fresh `origin/main` unless deliberately siloed. At wrap-up, confirm work is pushed and merged (or in an open PR); if anything stays local or unmerged, state "local only, not merged to `origin/main`" with ahead/behind counts and ask.
- Every change reaches `main` through a pull request, and both `checks` legs
  (`ubuntu-latest`, `windows-latest`) must pass on a branch that is up to date
  with `main`.
- Read [docs/release-integrity.md](docs/release-integrity.md) before any
  release, and before changing a workflow, `scripts/check-release.sh`,
  `scripts/publish-release.sh`, `scripts/bump-version.sh`, `.github/rulesets/`,
  or a requirements file. Before a release, also run
  `bash scripts/check-release.sh`. A published tag is never moved; the fix for
  a wrong one is a new version.
- Every workflow `uses:` names a commit SHA with a trailing comment naming the
  release. Every Python distribution is declared in a requirements file with a
  floor and no ceiling, never on a pip command line. A checkout whose job needs no credential
  sets `persist-credentials: false`. `bash scripts/check-supply-chain.sh` checks
  the pins and the requirements files.
