# Repository history and design reasons

Moved out of the root `AGENTS.md` on 18 December 2026, so that file holds only
the rules an agent follows. Each section below gives the history or the reason
behind one of those rules. Release, branch and supply-chain history is in
[`release-integrity.md`](release-integrity.md); credits are in
[`provenance.md`](provenance.md).

Contents:
- [The fork](#the-fork)
- [Codex and upsum](#codex-and-upsum)
- [The authoring gate](#the-authoring-gate)
- [Licences inside skill directories](#licences-inside-skill-directories)
- [The manifest and the install lists](#the-manifest-and-the-install-lists)
- [Hooks](#hooks)
- [The live layer of test-skills.sh](#the-live-layer-of-test-skillssh)
- [Nested AGENTS.md files](#nested-agentsmd-files)
- [The missing-gate-skill rule](#the-missing-gate-skill-rule)

## The fork

Lexideck Dovetail is a fork of OpenCnid Labs' Dovetail
([cnidrs/dovetail](https://github.com/cnidrs/dovetail), formerly
OpenCnid/dovetail) at commit `356c096`. It adds `project-dev`, `project-docs`,
headless seats and a verdict filter in `judge-composition`, and the pack-wide
hooks. `provenance.md` records where each skill came from and the commit it
arrived at.

Until 0.3.0 upstream held each skill as a git submodule. The monorepo move
copied the skill directories in, so this repository has no submodules, pins,
`vendor/` checkouts or sync step. The source repositories upstream remain the
archive of their own history.

## Codex and upsum

`upsum` was manual-only upstream. This fork lets the agent start it when asked
or when a workflow calls for it, on both hosts.

## The authoring gate

The gate is upstream's house rule, kept here. The body check exists because the
Skill tool reports that it launched, and the body lands as a separate message;
a launch report alone is not evidence that the body arrived.

## Licences inside skill directories

`install.sh` copies a skill directory and nothing above it, so a skill that
leaned on the root `LICENSE.md` would ship with no licence at all. For a CC BY
or Apache skill, the licence file in the directory is the attribution term.

## The manifest and the install lists

`plugin.json` ships no `skills` key because the loader discovers
`skills/*/SKILL.md`, the way `obra/superpowers` does. `install.sh` still
enumerates every skill, and `test-skills.sh` counts its list against the
directories on disk, so a skill added to one and not the other fails loudly
instead of installing on one route and not the other.

## Hooks

- **Evidence-first at session start.** `hooks/evidence-first.md` is the
  instruction measured in a pre-registered practice study (Claude Opus 5.5,
  6 December 2026; [`evidence-first/STUDY.md`](evidence-first/STUDY.md)). A
  shortened version would be untested. It adds 724 tokens each time it runs
  (measured on Claude Code 2.1.337).
- **Why only one SessionStart hook.** Every token a `SessionStart` hook injects
  is paid in every session, again after `/clear` and again after compaction.
  Upstream removed an earlier session-start hook for that reason. This fork
  carries one because the evidence-first instruction must be in context before
  the first reply and is the one pack-wide rule with a measurement behind it.
- **The subagent-composition expansion hook** fires only when a user types the
  command. When the model starts the skill through the Skill tool, the skill
  body carries the same instruction. Upstream's `AGENTS.md` for that skill held
  that a hook there echoes a static string and nothing else; that rule is kept
  for this hook only, because the root `hooks/` also runs bash and Python.
- **`hooks/run-hook.cmd`** is a polyglot wrapper that runs as a Windows batch
  file or a bash script. It is MIT, from `obra/superpowers`, and carries its own
  notice.
- **Why matchers take the prefix.** Claude Code reports a plugin skill's command
  as `lexideck-dovetail:<name>`, and a bare name in a matcher is an exact string
  that never matches it.
- **Why a skill's own hooks are inert.** A skill's `.claude-plugin/plugin.json`
  and `hooks/` are not honoured when the skill loads as a component of this
  plugin. They take effect only where the skill directory is installed on its
  own, as `install.sh` does, so pack-wide behaviour lives in `hooks/hooks.json`
  at the root.
- **The milestone-removal reminder** (`hooks/project_dev_hooks.py`) compared
  milestone line texts until 18 December 2026, so closing a stage box with
  evidence appended to the line read as a removal and told the model to mark a
  finished milestone dropped. It now fires when an old line's text no longer
  starts any milestone line, so appended evidence passes and a replaced line
  still fires; `scripts/test-hooks.py` holds both cases.

## The live layer of test-skills.sh

From a POSIX shell that invokes a Windows `claude.exe` (WSL, for example), the
layer names `CLAUDE_CONFIG_DIR` in `WSLENV` and converts the path argument. It
decides that from which converter the shell has and what `claude` resolves to,
never from the operating system's name, because a Linux-native CLI needs no
conversion. `scripts/test-skills-paths.sh` grades that decision with no CLI
present.

## Nested AGENTS.md files

`docs/self-play/` and `docs/subagent-composition/` each carried the upstream
repository's `AGENTS.md`. A host loads an `AGENTS.md` in any folder it reads, so
those upstream rules (for example "the source wins and the copy is
regenerated" for `vendor/`, and "`hooks/hooks.json` is the only executed file")
contradicted this repository's rules in any session that opened those folders.
On 18 December 2026 both were renamed `UPSTREAM-AGENTS.md`, and
`docs/self-play/vendor/` was declared a frozen snapshot at `492a29c`.
`docs/project-dev/evals/files/tiny-tokenizer/AGENTS.md` stays: it is an eval
fixture.

## The missing-gate-skill rule

Four places gave four rules for a missing gate skill: the subagent-composition
hook ("note it once and continue"), self-play's interface (a hard stop), the
upstream self-play `AGENTS.md` ("author nothing"), and the root `AGENTS.md`
(silent). On 18 December 2026 the root `AGENTS.md` took one rule: inside this
repository a missing gate skill stops authoring, and the hook's continue clause
applies to user projects. The hook string is unchanged, because a test pins it
equal to the skill's copy.
