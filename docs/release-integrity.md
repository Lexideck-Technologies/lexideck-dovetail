# Release integrity

Contents:
- [Releasing](#releasing): the release check, publishing, the publishing identity
- [Branch settings](#branch-settings)
- [Supply chain](#supply-chain)
- [The three states](#the-three-states-and-why-the-distinction-is-the-whole-subject)
- [What is established today](#what-is-established-today)
- [1. Signed-tag verification](#1-signed-tag-verification)
- [2. Checksums, SBOM and provenance artifacts](#2-checksums-sbom-and-provenance-artifacts)
- [3. The GitHub ruleset](#3-the-github-ruleset-for-lexideck-dovetail--v-tags)
- [4. Branch protection is not tag protection](#4-branch-protection-is-not-tag-protection)
- [5. The publishing identity and its minimum permissions](#5-the-publishing-identity-and-its-minimum-permissions)
- [Verifying a release you received](#verifying-a-release-you-received)
- [What this cannot establish](#what-this-cannot-establish)

This document holds the release rules (moved from the root `AGENTS.md` on
18 December 2026): whether a release should happen, how it is cut, and what a
person who received a release can establish about it.

Not to be confused with [`docs/provenance.md`](provenance.md), which records
where each skill's source repository was and at which commit its content
arrived. That is provenance in the archival sense. This is provenance in the
supply-chain sense: signatures, digests and attestations over what ships.

## Releasing

**State on 7 December 2026:** the first release, `lexideck-dovetail--v0.5.6`, was published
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

### The publishing identity and the release environment

**The publishing identity should be a GitHub App.** Whether the Actions app can
be granted ruleset bypass is not documented, so the workflow does not depend on
it. Set the repository variable `RELEASE_BOT_APP_ID` and the secret
`RELEASE_BOT_PRIVATE_KEY`, and it publishes as an App that can be named in the
bypass list; leave them unset and it publishes as `github.token`. A tag pushed
with `GITHUB_TOKEN` does not trigger `push` workflows, so `release.yml` would not
audit it; a tag pushed with an App token does. Neither the variable nor the
secret was set on 7 December 2026.

**That key belongs in an environment secret.** The publish job names the
`release` environment. `workflow_dispatch` runs the copy of the workflow on the
dispatched ref, so a branch carrying a gutted `release-publish.yml` could read a
repository secret. An environment secret is reachable only from a job naming
that environment, and only from a ref the environment's deployment rule allows.
Create the `release` environment, limit it to `main`, and add required
reviewers so a publish needs a second person. No `release` environment exists
yet; GitHub creates one with no protection rules, which approves instantly, the
first time a job names it.

### What tags do not govern

The README's install route adds the marketplace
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

## Supply chain

Two things run here that nobody in this repository wrote: the actions the
workflows call, and the distributions they install.
`scripts/check-supply-chain.sh` checks both, and `checks` runs it on both legs.

**Every `uses:` names a commit, and a trailing comment says which release that
commit was.** A major tag is a pointer its owner can force-move, so `@v7` means
whatever the tag resolves to when the runner asks. The comment is half the pin
and is checked too: a bare SHA cannot be audited without cloning upstream.
Re-check one with `gh api repos/<owner>/<repo>/git/ref/tags/<tag>`. The pins on
18 December 2026: `actions/checkout` v7.0.1, `actions/setup-python` v7.0.0,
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

## The three states, and why the distinction is the whole subject

Every check below can come back three ways, and collapsing them into two is the
failure this document exists to prevent:

| state | meaning | verdict |
|---|---|---|
| established | asked, and the evidence answered | `ok` |
| a real negative | asked, and the answer is no | `FAIL`, exit 1 |
| could not ask | the evidence is not readable here | `SKIP`, exit 2 |

A tag carrying a signature block that this clone holds no key for is the third,
not the first. A tool that reports it as a pass has not verified a release; it
has reported that it did not look. `scripts/verify-release.sh` ends such a run at
`INCOMPLETE` and exit 2, never at passed, and `--strict` collapses that 2 into a
1 for callers that want a single non-zero.

## What is established today

**This fork's first release tag is `lexideck-dovetail--v0.5.6`**, published on
7 December 2026 by an admin running `scripts/publish-release.sh --publish`
locally. `release.yml` ran on the tag and passed; `release-publish.yml` has not
run. Installs follow `main` either way.

State of this repository, checked 7 December 2026:

| property | state |
|---|---|
| release tags published | `lexideck-dovetail--v0.5.6`: an annotated tag object with no signature block (`verify-release.sh` check 2 fails, as expected) |
| a checksum manifest ships with a release | no; the release carries no assets |
| an SBOM or provenance attestation ships | no |
| the tag ruleset exists as a reviewable file | yes, `.github/rulesets/dovetail-release-tags.json` |
| that ruleset is imported and active on GitHub | yes, ruleset id 28907179; repository admins can bypass it (§ 3) |

Upstream history, for reference: on 2026-08-06 upstream
([cnidrs/dovetail](https://github.com/cnidrs/dovetail)) measured its five
published tags `dovetail--v0.2.0` … `dovetail--v0.4.1` on git-bash 5.2.37,
git 2.47.1.windows.1, Windows 10. All five were annotated tag objects, none
carried a signature block, and none of the releases carried assets. This fork
uses the same publish route, so its tags are annotated and unsigned too.

Unsigned tags are a property of the publish route rather than an oversight
to be patched in the tag: `scripts/publish-release.sh` creates the tag with
`gh api --method POST repos/{owner}/{repo}/git/tags`, and that endpoint has no
signing input. Signing is therefore a change to *how a release is cut*, not a
flag to add to an existing step. § 1 says what the change is.

## 1. Signed-tag verification

**To verify a tag you have fetched:**

```bash
git fetch --tags origin
bash scripts/verify-release.sh lexideck-dovetail--v<version>
```

It reports, in order: whether the ref resolves here at all, whether it is an
annotated tag object or a bare ref, whether a signature block is present, and
whether anything in this clone can judge that signature. It writes nothing,
fetches nothing, and creates no ref.

**What a pass means, and what it does not.** `signature verified against a key
this clone already trusts` says the tagged bytes are intact and names a key it
matched. It does not say that key belongs to somebody entitled to publish this
pack — that is a question about the keyring, which the script does not audit and
cannot. Establishing *whose* key it is means pinning the expected identity
somewhere a verifier can read it, which is the `allowed_signers` file below.

**To make signing possible, in order:**

1. Choose the signing identity. It must be the same identity that publishes, or
   the signature attests to a second party who did not cut the release. Where
   the publisher is a GitHub App (§ 5), an SSH signing key held as an
   environment secret is the tractable form; a personal PGP key held by one
   human is the form that stops working when that human does.
2. Commit an `allowed_signers` file naming the identity, and point verification
   at it, so that "verified" means "verified as ours" rather than "verified as
   someone's":
   ```bash
   git config gpg.ssh.allowedSignersFile .github/allowed_signers
   ```
3. Replace the tag-object creation in `scripts/publish-release.sh`. The REST
   endpoint cannot sign, so the publish job must instead create the object
   locally with `git tag -s` and push the ref — which changes what permissions
   that job needs and what the ruleset must let through. Do not add
   `required_signatures` to the ruleset before this lands (§ 3).
4. Only once tags are signed does adding this to the release gate make sense.
   Until then `scripts/verify-release.sh` is a report, not a gate, and is
   deliberately not wired into `checks.yml` as a blocking step — a check that
   fails on every commit teaches people to ignore it.

## 2. Checksums, SBOM and provenance artifacts

A release currently ships no assets, so there is nothing to hash and the
question does not arise. It arises the moment one does, and the shape is fixed
here so that it is not decided under time pressure during a release.

**Expected artifact set**, for a release that ships assets at all:

| file | what it establishes |
|---|---|
| `SHA256SUMS` | the bytes received are the bytes published |
| `SHA256SUMS.asc` or `.sig` | those digests are ours, not a rewrite |
| `*.spdx.json`, `*.cdx.json` or `*.intoto.jsonl` | what the release is made of, or how it was built |

A manifest without the signature over it proves internal consistency and
nothing about origin — anyone who can replace the artifacts can replace the
manifest. That is why the second row is a finding in its own right rather than a
nicety.

**Generation** belongs in the publishing job, after the gate and before the
release object is created, so that a failure leaves no announced release
pointing at unverified bytes:

```bash
sha256sum -b dist/* > dist/SHA256SUMS
gh release upload "$TAG" dist/SHA256SUMS dist/*
```

**Verification:**

```bash
gh release download lexideck-dovetail--v<version> --dir ./release-assets
bash scripts/verify-release.sh --artifacts ./release-assets lexideck-dovetail--v<version>
```

**Digests are taken over the bytes on disk**, in binary mode, and this
repository has already paid for getting that wrong once: five of the six hashes
in `docs/self-play/vendor/HASHES.txt` were computed against CRLF working copies
and verified on no fresh clone. `.gitattributes` pins `eol=lf` for tracked
files, but a release asset is not a tracked file — it is whatever the build
wrote — so the manifest must be generated from the same bytes that are uploaded,
in the same job, and never regenerated from a checkout afterwards.

## 3. The GitHub ruleset for `lexideck-dovetail--v*` tags

`.github/rulesets/dovetail-release-tags.json` is the ruleset as a reviewable
file: target `tag`, enforcement `active`, `refs/tags/lexideck-dovetail--v*`.
**GitHub imports that file; it never reads it from this repository.** The
two stay in step only while somebody re-imports after a change, and nothing in
CI can detect divergence — `scripts/test-release-publish.sh` checks the file's
own bytes against this pack's name, which proves the document is self-consistent
and proves nothing about the live setting. To compare them, read the live
ruleset with
`gh api repos/Lexideck-Technologies/lexideck-dovetail/rulesets/28907179` and
check its `conditions`, `rules` and `bypass_actors` against the file.

Required rules, all four:

| rule | closes |
|---|---|
| `creation` | a tag cut by anything other than the publishing identity |
| `update` | a published tag repointed at another commit |
| `deletion` | a published tag removed and re-cut |
| `non_fast_forward` | a tag moved *backwards* without ever being deleted |

`non_fast_forward` is the one most easily dropped as redundant. It is not:
`update` and `deletion` are the routes people think of, and moving a ref to an
earlier commit is the route that leaves the tag looking untouched. As of this
commit `scripts/test-release-publish.sh` requires all four; before it, it
required three, and the fourth could have been deleted from the file with CI
staying green.

**`bypass_actors` holds one actor: the repository Admin role** (`RepositoryRole`,
`actor_id` 5, `bypass_mode` `always`). The file and the live ruleset agree on
this. It means a repository admin can create, move or delete a
`lexideck-dovetail--v*` tag by hand, and nobody else can. The identity
`release-publish.yml` runs as is not on the list: with no publishing App
configured it runs as `github.token`, which the `creation` rule should refuse.
That follows from the bypass list and has not been tested by a dispatch. When a
publishing App exists, add it to the list in both places. Do not add a
placeholder with `actor_id: 0`, which reads as configured and grants nothing.

**`required_signatures` is deliberately absent.** GitHub's tag rulesets offer
it, and adding it today would break the only sanctioned publish route, because
`gh api POST /git/tags` cannot produce a signature. It is the last step of § 1,
not the first — adding it before signing works converts a documented gap into an
outage.

**Importing is a manual step and cannot be automated from here.** Settings →
Rules → Rulesets → New ruleset → Import a ruleset, then select the JSON. Re-import
after any change to the file, and record when you did.

**Live in this repository since 6 December 2026** as ruleset id 28907179.
Created from this file with
`gh api -X POST repos/Lexideck-Technologies/lexideck-dovetail/rulesets` by a
repository admin, who added the Admin role as the bypass actor at creation. The
file was brought into line with that bypass list on 7 December 2026. Until a
publishing App exists, only an admin can cut a release tag.

## 4. Branch protection is not tag protection

They are different targets with different failure modes, and a repository can
have either without the other.

| | protects | against | where configured |
|---|---|---|---|
| branch protection | `main` | merging work the checks did not run on | repository settings; set on `main` since 7 December 2026 (pull request required, both `checks` legs required and up to date, admins included), see [Branch settings](#branch-settings) |
| tag ruleset | `refs/tags/lexideck-dovetail--v*` | a release tag nobody's gate produced | repository settings; file at `.github/rulesets/` |

Branch protection on `main` says nothing about tags: a tag is a pointer and can
be pushed by hand at any commit, protected branch or not. Tag protection says
nothing about `main`: a ruleset over `refs/tags/` does not care what merged.
Configuring one and assuming the other is covered is the specific mistake this
section exists to name.

The one place they meet is the `release` environment's deployment-branch rule,
which restricts *which ref may dispatch a publish* to `main` — a branch-side
control that guards a tag-side action. It is described under
[The publishing identity and the release environment](#the-publishing-identity-and-the-release-environment),
and it is settings-side like the rest. No `release`
environment exists in this repository yet.

## 5. The publishing identity and its minimum permissions

[The publishing identity and the release environment](#the-publishing-identity-and-the-release-environment)
covers why the identity should be a GitHub App and why the key is an
environment secret rather than a repository secret. What belongs here is the
permission floor, as a thing to check against rather than to reason out again:

| workflow / job | permissions | why not less, why not more |
|---|---|---|
| `checks.yml` | `contents: read` | checkout only; it publishes nothing |
| `release.yml` | `contents: read`, `actions: read` | it audits a tag after the fact; `actions: read` is the Actions API query for whether `checks` passed |
| `release-publish.yml` (workflow) | `{}` | every scope granted per job, so the default is nothing |
| `release-publish.yml` → `validate` | `contents: read`, `actions: read` | runs the gate in the mode that cannot write |
| `release-publish.yml` → `publish` | `contents: write`, `actions: read` | the tag object, the ref and the release object; nothing else |

Two properties are load-bearing and are asserted by
`scripts/test-release-publish.sh` on every push and pull request: exactly one job
may write, and it waits on a job that cannot. A permission granted for the last
step of a run is granted for all of it, so keeping the read-only answer in a job
that never held the write is what makes "it passed" separable from "it
published".

Signing (§ 1) changes this table. Creating the tag locally with `git tag -s` and
pushing it still needs only `contents: write`; reading the signing key needs the
environment, not a broader token. If a proposed signing design asks for
`id-token: write` or any scope beyond `contents`, that is the signal to check
whether it is doing something other than signing a tag.

## Verifying a release you received

The whole procedure, for somebody who is not the publisher, once a tag has been
published:

```bash
git clone https://github.com/Lexideck-Technologies/lexideck-dovetail.git
cd lexideck-dovetail
git fetch --tags origin
bash scripts/verify-release.sh --strict lexideck-dovetail--v<version>
```

`--strict` is right here: a consumer wants a single non-zero for "this is not
established", and does not care whether the reason was a real negative or an
unreadable one. Drop it to see the difference.

## What this cannot establish

Said here rather than found later.

- **Whether the ruleset is actually active on GitHub.** Nothing in a clone or
  in CI reads the repository's settings. The file is a reviewable record of
  intent; treat a green CI run as evidence about the file and about nothing
  else. The `gh api` call in § 3 reads the live setting.
- **Whether the signing key belongs to whoever may publish.** A verified
  signature names a key. Binding that key to an identity is what
  `allowed_signers` is for, and until § 1 step 2 lands there is nothing to bind
  against.
- **What `main` ships to everyone else.** [What tags do not govern](#what-tags-do-not-govern)
  records that the install route the README documents resolves the default branch and consults no tag, so
  every guarantee above governs the routes that *do* resolve tags — a dependency
  range against `lexideck-dovetail--v*`, or a source pinned with `#ref`. A consumer on
  the documented route receives `main`'s tip, and none of this describes it.
- **That an SBOM's contents are true.** `scripts/verify-release.sh` reports that
  such a document is present. Reading one and judging its claims is a different
  tool, and saying otherwise here would be the overclaim the rest of this
  document is written against.
