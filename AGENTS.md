# AGENTS.md

> Instructions for AI agents working in or consuming this repository. Human? The
> [README](README.md) is friendlier.

## What this repo is

**The source of truth for ten skills**, in one repository, plus a plugin
manifest, pack-wide hooks, and the scripts that install and test them.

This is Lexideck Dovetail, a fork of OpenCnid Labs' Dovetail
([cnidrs/dovetail](https://github.com/cnidrs/dovetail), formerly
OpenCnid/dovetail) at commit `356c096`. It adds `project-dev`, `project-docs`,
headless seats and a verdict filter in `judge-composition`, and the hooks
described below. `docs/provenance.md` records where each skill came from and the
commit it arrived at.

## Codex support

Codex discovers this same source tree through `.agents/skills/`. Each entry is a
symlink into `skills/<name>/`; do not create a second editable Codex copy. Add,
rename, or remove a skill in `skills/`, then update the bridge and run
`bash scripts/test-codex-skills.sh` along with the Claude checks. On a host
whose Git cannot materialize symlinks, run it with `--installer-only` to verify
the portable installation route instead.

In Codex, invoke the manual-only workflow as `$spark-steering`. Its
`agents/openai.yaml` policy disables implicit invocation. Claude Code keeps
`/lexideck-dovetail:spark-steering` as typed only. `upsum` was manual-only
upstream; this fork lets the agent start it when asked or when a workflow calls
for it, on both hosts.

## Edit skills here; never edit a mirror

There are no submodules, no pins, no `vendor/` checkouts and no sync step.
**Edit skills in `skills/`.** The source repositories upstream remain the archive
of their own history.

The one rule about not editing applies to a subset of files: **never edit a
mirror.** Several skills carry `references/` files that are byte-pinned copies
of documents from elsewhere, with their blob SHAs recorded in the neighbouring
`README.md`. Their internal links point at the originating layout and do not
resolve here. That is correct: repairing one ends its byte-identity and breaks
the verification the recorded SHA exists for.

## The gate binds work in this repository

A session that authors bytes which will enter a model's context as instruction
invokes **`prompt-engineering`** and **`hypershot-protocol`** first, via the
Skill tool, in the session doing the writing, before its first authored byte,
and authors against them. A README that agents read, a manifest description, a
script's help text: all the same act under different filenames. This is
upstream's house rule, kept here.

**Only the invocations satisfy this.** A commit message naming the two skills, a
checklist tick, or this paragraph quoted back each describe the gate and none of
them opens it. Confirm each body actually arrived: the tool reports that it
launched and the body lands as a separate message, so name a section heading you
can see in this session's context before citing either skill. If none is there,
invoke it again.

Both skills live in `skills/` here. Reading a copy does not open the gate;
installing it so it can be invoked does.

## Working here

- **A skill directory is exactly what should land in `~/.claude/skills/<name>/`.**
  Nothing else goes in it, and nothing it needs stays out. That includes the
  licence: `install.sh` copies the directory and nothing above it, so a skill
  leaning on the root `LICENSE.md` ships with no licence at all. Every skill here
  carries its own. For a CC BY or Apache skill that file is the attribution
  term.

  Research that is *about* a skill rather than part of it lives in
  `docs/<name>/`: findings, probe harnesses, validation records, design notes.
  If a skill's `references/` cites one of those, the link crosses out of the
  skill directory and will not survive an install. Check it resolves, and write
  it as a repository link so a reader can open it on GitHub.
- **`plugin.json` ships no `skills` key.** The loader auto-discovers
  `skills/*/SKILL.md`, the way `obra/superpowers` does. `install.sh` still
  enumerates every skill explicitly, and `test-skills.sh` counts its list against
  the directories on disk, so a skill added to one and not the other fails
  loudly instead of installing on one route and not the other.
- **Pack-wide hooks live in `hooks/hooks.json`, and only the plugin route
  carries them.** Four hook events. None denies a tool call or sets a permission
  decision, and all fail open:
  - `SessionStart` (matcher `startup|clear|compact`): `hooks/session-start`
    injects `hooks/evidence-first.md` byte for byte. That text is the
    instruction measured in a pre-registered practice study (Claude Opus 5.5,
    6 December 2026; `docs/evidence-first/STUDY.md`). A shortened version would
    be untested, so edit it only with a new measurement. It adds 724 tokens each
    time it runs (measured on Claude Code 2.1.337). Setting
    `LEXIDECK_DOVETAIL_EVIDENCE_FIRST=0` turns it off.
  - `PreToolUse` on `Bash|PowerShell` and `PostToolUse` on `Write|Edit`:
    `hooks/project-dev` runs `hooks/project_dev_hooks.py`, which acts only
    where a `project-dev.json` sits at or above the working folder or the
    edited file. Design: `docs/project-dev/hooks-design.md`.
  - `UserPromptExpansion` with matcher `^(lexideck-dovetail:)?subagent-composition$`:
    an `echo` command adds the instruction to load `prompt-engineering` and
    `hypershot-protocol` before drafting a sub-agent prompt. Its text is
    identical to the one in `skills/subagent-composition/hooks/hooks.json`, and
    a test holds them equal. It fires only when a user types the command; when
    the model starts the skill through the Skill tool, the skill body carries
    the instruction.
  - The first three go through `hooks/run-hook.cmd`, a polyglot wrapper that
    runs as a Windows batch file or a bash script. It is MIT, from
    `obra/superpowers`, and carries its own notice.
    `scripts/test-hooks.py` pipe-tests every hook, and `checks` runs it on both
    legs.

  The `install.sh` route copies skill directories only, so it installs no
  pack-wide hooks.

- **Adding a hook is harder than it looks.** A skill's own
  `.claude-plugin/plugin.json` and `hooks/` are not honoured when the skill
  loads as a component of this plugin; they can take effect only where the
  skill directory is installed on its own, as `install.sh` does. Pack-wide
  behaviour has to live in `hooks/hooks.json` at this root. Matchers that
  name a skill must accept the plugin prefix: Claude Code reports a plugin
  skill's command as `lexideck-dovetail:<name>`, and a bare name in a matcher
  is an exact string that never matches it.

  Every token a `SessionStart` hook injects is paid in every session, again
  after `/clear` and again after compaction. Upstream removed an earlier
  session-start hook for that reason. This fork carries one because the
  evidence-first instruction must be in context before the first reply and is
  the one pack-wide rule with a measurement behind it. A rule that only some
  skills need belongs in those skills' bodies.

- **A skill that loads is not a skill that works.** `scripts/test-skills.sh`
  proves each body reaches the session and cannot prove the model acts on it.
  Keep that distinction in anything you write about it.
- **Claims carry their evidence state.** Where a README or a comment records a
  measurement, record when it was taken and on which version, because a bare
  number cannot go stale loudly. If you verify something marked unverified,
  replace the caveat with what you observed and on which version. Do not quietly
  delete it.
- **Attribution is not decoration.** The prompt-engineering toolkit and the
  hypershot technique are Matthew Murphy's. Any document here that teaches the
  technique credits him. The `skills/<name>/` layout and the auto-discovered
  manifest follow `obra/superpowers`. Keep the README credits table in step
  with each skill's `LICENSE` and `CREDITS.md`.

## What arrives from outside

Two things run here that nobody in this repository wrote: the actions the
workflows call, and the distributions they install.
`scripts/check-supply-chain.sh` checks both, and `checks` runs it on both legs.

**Every `uses:` names a commit, and a trailing comment says which release that
commit was.** A major tag is a pointer its owner can force-move, so `@v7` means
whatever the tag resolves to when the runner asks. The comment is half the pin
and is checked too: a bare SHA cannot be audited without cloning upstream.
Re-check one with `gh api repos/<owner>/<repo>/git/ref/tags/<tag>`. The pins
today: `actions/checkout` v7.0.1, `actions/setup-python` v7.0.0,
`actions/create-github-app-token` v2.2.2. That last one is the end of its line
(its current major is v3), so moving it is a deliberate decision, not a bump.

Pinning moves the trust from "the tag owner will not repoint this" to "the
commit named here was read once". It does not prove the pinned commit is benign
or that the actions it calls are pinned in turn.

**`persist-credentials: false` where nothing needs the credential, which today
is `checks.yml` alone.** That job runs shell and Python out of a pull request's
head, and every `git` call in it is local or runs against a fixture under
`$TMPDIR`. The release checkouts keep their credential: each runs
`git fetch origin`, and `publish-release.sh` asks `git ls-remote` whether a tag
is already published. Those work anonymously only while the repository is
public, and a release gate should not depend on that.

**Every distribution is declared in a requirements file with a floor, and none
is named on a pip command line.** The floor is a floor and not a range because
`skills/better-skill-creator/requirements.txt` ships: `install.sh` copies it
into `~/.claude/skills/`, and a ceiling would narrow what a user's machine may
already satisfy. `PyYAML>=5.4` because 5.4 is the highest version a published
advisory names as fixed; the code itself needs 5.1, and its one `yaml.load`
passes a `SafeLoader` subclass, so none of those advisories is reachable from
this package. The raise protects the machine it lands on.

The check finds the requirements files the workflows install from, follows `-r`
includes out of them, and then adds anything tracked that looks like a
requirements file, so a file with an unusual name cannot carry an unbounded pin
past it.

Not covered: `skills/upsum/scripts/checks.py` imports `yaml` behind a
`try/except ImportError`, and that skill ships no requirements file, so an
optional dependency is declared nowhere. The check grades declarations that
exist and cannot see one that was never made.

## Adding a skill

1. Create `skills/<name>/` with a `SKILL.md` whose frontmatter `name` matches the
   directory, and put a licence in it.
2. Add the same path to `SKILLS` in `scripts/install.sh` **and** in
   `scripts/test-skills.sh`.
3. Add a row to the README table, and say what it is *for* rather than what it is.
   Add its credit to the README credits table.
4. Run `bash scripts/test-skills.sh`. The inventory check fails if `skills/` and
   the lists disagree, and the live layer fails if the body never reaches a
   session. Exit 2 is not a pass. It means the layer could not look: no `claude`
   on `PATH`, an unknown flag, a path converter that answers nothing, or no
   confirmation that `CLAUDE_CONFIG_DIR` reached the CLI. A failed
   `marketplace add` or `plugin install` exits 1, because that is a failure of
   the thing under test.

   From a POSIX shell that invokes a Windows `claude.exe` (WSL, for example), the
   layer names the variable in `WSLENV` and converts the path argument. It
   decides that from which converter the shell has and what `claude` resolves
   to, never from the operating system's name, because a Linux-native CLI needs
   no conversion. `--plan` prints the decision and runs nothing. CI runs
   `--static` as the inventory step and `scripts/test-skills-paths.sh`, which
   grades the decision with no CLI present. The live layer runs only locally.

Nothing needs to be published elsewhere first, and nothing needs a pin.

## Releasing

**State today:** the first release, `lexideck-dovetail--v0.5.6`, was published
on 7 December 2026. An admin ran `scripts/publish-release.sh --publish` from a
local checkout of `main`; the gate passed, and the tag is annotated and unsigned.
`release.yml` ran on the tag and passed. `release-publish.yml` has not run: no
publishing App and no `release` environment exist, so an admin cuts each release
the same way. Installs follow `main` either way; a tag names a version people can
cite and verify. The rules below govern every tag.

`.version-bump.json` names every place the version is written, and
`scripts/bump-version.sh` moves them together; `--check` exits non-zero when they
disagree. The marketplace entry carries `strict: true`, and `claude plugin tag`
refuses to tag when `plugin.json` and the marketplace entry disagree. Add an
entry to `RELEASE-NOTES.md`, then release a commit that is already `main`'s tip.

### The release check

Run `bash scripts/check-release.sh` before a release and read what it says. It
asks six things:

1. the manifests agree with each other;
2. the pack name and version (the tag's, or in HEAD mode the version HEAD would
   ship) match the commit's manifests;
3. the marketplace entry's source is `./`, so it installs this repository;
4. `RELEASE-NOTES.md` has an entry for the version;
5. the commit is on `main` (in HEAD mode, *is* `main`'s tip);
6. `checks` concluded success **on that exact SHA**. The script asks the Actions
   API for every run on the SHA and counts those whose conclusion is success,
   because a run's `status` can lag behind its conclusion.

`.github/workflows/release.yml` asks them again when a tag is pushed. Check 6 is
why the script exists: `checks.yml` runs on commits, so a tag can point at a
commit whose fixes landed later.

**Two modes.** With no tag named, or with `--head`, it grades `git rev-parse
HEAD` and requires HEAD to be `main`'s tip. It also fails if the version HEAD
would ship is already tagged, because a version ships once and the repair is a
bump. When the clone holds no release tags at all, it asks origin with
`git ls-remote`: none there means this is the first release, and a tag there
that the clone has not fetched is a SKIP, fatal under `--strict`. Name a tag and it grades that tag's commit and requires only that the
commit is on `main`; it exits 2 when this clone has no ref for the tag, rather
than grading HEAD under the tag's name.

**It needs tags and a current `main`.** The already-released check reads
`refs/tags/`, so a `--depth 1` or `--no-tags` clone reports that it could not
run rather than passing. The check prefers `refs/remotes/origin/main`; with only
a local `main`, it prints a SKIP above the verdict, and `--strict` makes that
fatal. Fetch first. `release.yml` keeps `fetch-depth: 0` and fetches `main`
before either mode, and `test-release-check.sh` asserts it does.

**It grades the commit, not the working tree.** The version-bearing files come
out of the commit through `git show`, and a run with uncommitted changes says so
above the checks. Every object is confirmed a blob with `git cat-file -t` before
its bytes are read. `.version-bump.json` is read from the commit too, which makes
the commit an input:

- each listed path must be relative, normalised and free of `..` before
  anything is opened;
- `scripts/bump-version.sh` is refused by name as a listed path, and the
  checkout's copy is placed into the snapshot last, so the gate never runs a
  script out of the tagged commit;
- the list must cover a floor of three `<path> <field>` pairs written into
  `check-release.sh`, so a commit cannot narrow what it is graded on.

Two reads from the checkout remain, on purpose: the pack name used to parse the
tag's shape, and `scripts/bump-version.sh` itself. So check 1's verdict depends
on the checkout's tooling. If you change how `bump-version.sh` finds its root,
check that check 1 still grades the commit.

`plugins[0].name` in the marketplace entry is not compared against anything
here; `claude plugin tag` checks it against `plugin.json`.

**The tag name is input.** A tag must read
`lexideck-dovetail--v<major>.<minor>.<patch>`, optionally `-<prerelease>`;
anything else exits 2 before a manifest is opened. `release.yml` hands the tag to
the script through `env: RELEASE_TAG` and expands it quoted, because `${{ }}`
inside a `run:` body is substituted into the shell source before bash parses it.
`release.yml` picks its mode from `github.event_name`, not `ref_type`, because a
dispatch launched from a tag ref also reports `ref_type: tag`.

`scripts/test-release-check.sh` holds all of this in place in throwaway
repositories, including a commit whose `.version-bump.json` lists a path
outside the snapshot, with a canary that must stay byte-identical. It runs in
`checks`; if you add a workflow, it also tells you whether a `run:` body reads
an attacker-nameable context.

### Publishing

`release.yml` runs on `push: tags`, so the tag is public before the run starts.
It audits and cannot prevent a bad tag, and it keeps `contents: read` so it can
never delete a tag somebody may already have installed.

The tag is made by `.github/workflows/release-publish.yml`, which only a person
can start. It takes a full 40-character commit SHA, the version that commit
ships, and a confirmation that defaults to `dry-run`.
`scripts/publish-release.sh` calls the six checks before it writes anything.
Run by hand with `--dry-run`, it writes nothing and reports what would ship.

- **The version is typed twice on purpose.** Every other fact is read from the
  commit, so naming the wrong commit gets a coherent answer about the wrong
  release. The typed version is the one assertion the commit can contradict.
  The SHA is never a ref name, because `main` can move between the steps.
- **The commit must be `origin/main`'s tip.** A candidate approved while it was
  the tip is refused once `main` moves; re-dispatch rather than loosen the
  check. A commit that is the default branch's tip also cannot differ from it
  under `.github/workflows/`.
- **Two jobs, split on permission.** `validate` holds `contents: read` and
  `actions: read` and runs the mode that cannot write. `publish` adds
  `contents: write` and re-runs every check, because `main` can move during the
  approval between them.
- **The tag is annotated, in three calls:** the tag object, then the ref, then
  the release. `check-release.sh` resolves through the tag object, so a
  lightweight tag would change what it reads. The release object comes last, so
  a failure never announces a tag that does not exist.
- **A published tag is never moved.** When it is wrong, the fix is a new version.

### The tag ruleset

A tag pushed by hand is stopped only by a GitHub tag ruleset.
`.github/rulesets/dovetail-release-tags.json` is that ruleset as a reviewable
file: target `tag`, enforcement `active`, `refs/tags/lexideck-dovetail--v*`, and
the `creation`, `update`, `deletion` and `non_fast_forward` rules.

It is live as ruleset id 28907179, created 6 December 2026. Its bypass list
holds one actor, the repository Admin role (`RepositoryRole`, `actor_id` 5,
`bypass_mode` `always`), and the file carries the same list. So a repository
admin can create, move or delete a release tag by hand, and nobody else can.
`release-publish.yml` runs as `github.token` while no publishing App is
configured, and that identity is not on the list, so the `creation` rule should
refuse its tag. That follows from the bypass list; no dispatch has tested it.

GitHub imports the file and never reads it back. After changing either side,
compare them with
`gh api repos/Lexideck-Technologies/lexideck-dovetail/rulesets/28907179`.
`scripts/test-release-publish.sh` checks only the file: that it still names this
pack and carries all four rules.

Tags made by the publish route are annotated and unsigned, because
`gh api POST /git/tags` has no signing input. Upstream's five tags
(`dovetail--v0.2.0` to `dovetail--v0.4.1` in cnidrs/dovetail, measured
2026-08-06) were all annotated and unsigned. `docs/release-integrity.md` covers
that layer: the four rules the ruleset must keep, why `required_signatures` stays
off until signing works, and `scripts/verify-release.sh`.

**The publishing identity should be a GitHub App.** Whether the Actions app can
be granted ruleset bypass is not documented, so the workflow does not depend on
it. Set the repository variable `RELEASE_BOT_APP_ID` and the secret
`RELEASE_BOT_PRIVATE_KEY`, and it publishes as an App that can be named in the
bypass list; leave them unset and it publishes as `github.token`. A tag pushed
with `GITHUB_TOKEN` does not trigger `push` workflows, so `release.yml` would not
audit it; a tag pushed with an App token does. Neither the variable nor the
secret is set today.

**That key belongs in an environment secret.** The publish job names the
`release` environment. `workflow_dispatch` runs the copy of the workflow on the
dispatched ref, so a branch carrying a gutted `release-publish.yml` could read a
repository secret. An environment secret is reachable only from a job naming
that environment, and only from a ref the environment's deployment rule allows.
Create the `release` environment, limit it to `main`, and add required
reviewers so a publish needs a second person. No `release` environment exists
yet; GitHub creates one with no protection rules, which approves instantly, the
first time a job names it.

**What tags do not govern.** The README's install route adds the marketplace
with no `#ref`, and a marketplace source of `./` resolves the default branch. So
that route receives `main`'s tip and consults no tag, even after tags exist.
The rules above govern the routes that resolve tags: a dependency range against
`lexideck-dovetail--v*`, or a source pinned with `#ref`.

## Branch settings

Branch protection on `main`, set 7 December 2026:

- Every change goes through a pull request. No approving review is required.
- Both `checks` legs, `ubuntu-latest` and `windows-latest`, must pass, and the
  branch must be up to date with `main` before it merges. If `main` moves first,
  update the branch and wait for a new run.
- Admins are held to the same rules.
- Force-pushes to `main` and deleting `main` are refused.
- Squash, merge-commit and rebase merges are all allowed, and auto-merge is off.
  Pull requests so far have landed as merge commits.

`checks` runs on every pull request, on every push to `main`, and on demand. The
push-to-`main` run reports only after a change has landed.

Read the live settings with
`gh api repos/Lexideck-Technologies/lexideck-dovetail/branches/main/protection`.

Branch protection on `main` does not protect tags, and the tag ruleset does not
protect `main`. Each needs its own setting.
