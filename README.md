# Lexideck Dovetail

<p align="center">
  <img src="docs/assets/banner.svg" width="880"
       alt="The pack in three tiers. First, what each one gives you alone — a team of you running at once, a court for your own work, a model that plays itself to find the move, and so on. Second, what a group unlocks that no member can: the gate, the clean room, and what outlives the session, each labelled with how well it is evidenced. Third, all eight cut as a dovetail joint, coloured in runs of two, three and three by their group.">
</p>

**Ten skills that make Claude Code and Codex better at checking their own work, with hooks that keep judges and agents from raising objections they cannot support.**

A fork of [OpenCnid's Dovetail](https://github.com/OpenCnid/dovetail), by Lexideck Technologies.

## What this fork adds

- **Two skills.** `project-dev` runs a project in four judged stages (map the sources, set up the docs, build, then test or deploy), each closed by one judge panel and one fix round. `project-docs` gives each project document one job, so nothing planned reads as done and nothing done is lost between sessions.
- **Headless judge seats** in `judge-composition`: a runner that starts each seat as a clean, fenced command-line session and records every file it touched, and a filter that drops objections with no evidence or no consequence before anyone spends time on them.
- **Hooks, on by default.**
  - At session start, the evidence-first instruction that worked in a pre-registered practice study ([summary](docs/evidence-first/STUDY.md)): with it, Claude Opus 5.5 raised unsupported objections in 2 of 120 replies against 5 with no instruction, stopped aiming them at the user, and kept its accuracy. A pack that composes judge panels without this would hand you an objection engine. Turn it off with `LEXIDECK_DOVETAIL_EVIDENCE_FIRST=0`.
  - In a project that has a `project-dev.json`, reminders of which stage is open before a run that writes results, and when a stage's box is checked without its panel record. They never block anything.

[![license](https://img.shields.io/badge/license-CC_BY_4.0-3b7ddd)](LICENSE.md)
![skills](https://img.shields.io/badge/skills-10-58a6ff)

A skill is a page of instructions an agent reads when it's relevant. You don't
have to configure the six automatic skills: describe what you want in normal
words, and the matching one shows up.

These ten cover the parts of AI work that tend to go wrong quietly: writing
clear instructions, handing a job to a helper agent, checking whether an answer
actually holds up, and ending a session without losing what you learned.

## Install

Dovetail has additive paths for **Claude Code** and **Codex**. Both use the
same `skills/` source tree; the existing Claude plugin folders and workflows
stay in place.

### Claude Code

One way, about a minute. You get all ten skills and the hooks in every project on your
computer.

#### Ask your agent to do it

Paste this into Claude Code:

> Install the Lexideck Dovetail plugin for me. Run these two commands:
>
> `claude plugin marketplace add https://github.com/Lexideck-Technologies/lexideck-dovetail.git`
>
> `claude plugin install lexideck-dovetail@lexideck`
>
> Use the full `https://` address exactly as written. When it's done, tell me
> which `lexideck-dovetail:` skills you can see.

#### Or type it yourself

In Claude Code:

```
/plugin marketplace add https://github.com/Lexideck-Technologies/lexideck-dovetail.git
/plugin install lexideck-dovetail@lexideck
/reload-plugins
```

Either way, **use the full `https://` address**. The short `Lexideck-Technologies/lexideck-dovetail`
form connects over SSH and fails with *Permission denied (publickey)* if you
don't have SSH keys set up, even though this repo is public.

If your agent did the install for you partway through a session, run
`/reload-plugins` (or just restart Claude Code) so the new skills show up.

Skills from a plugin get a name prefix, so they can't clash with anything you
already have. You'll see them as `lexideck-dovetail:self-play` and so on.

### Codex

From a Dovetail checkout, start Codex in the repository root. Codex discovers
all ten skills through the checked-in `.agents/skills/` links, which point back
to the shared `skills/` folders. If a Windows Git checkout cannot materialize
those links as folders, use the installer below instead; it copies the full
skill directories and does not depend on symlink support:

```bash
git clone https://github.com/Lexideck-Technologies/lexideck-dovetail.git
cd lexideck-dovetail
codex
```

To install independent user copies for any Codex workspace, run this from the
Dovetail checkout:

```bash
bash scripts/install-codex.sh
```

That copies the ten skills to `~/.agents/skills`. To copy them into another
project instead, run `/path/to/dovetail/scripts/install-codex.sh --project` from
a target project **that has no `.agents/` directory yet**. Project install fails
closed when `.agents/` already exists, rather than risking a write through another
agent layout. The script also refuses `--project` in this checkout, because
Codex already sees the source links here and replacing them with copies would
create two editable trees.

## Did it work?

### Claude Code

Ask Claude: **"what skills do you have?"**

Eight of these should be in the list, each with a `lexideck-dovetail:` in front of it:

`prompt-engineering` · `hypershot-protocol` · `subagent-composition` ·
`judge-composition` · `self-play` · `better-skill-creator` · `project-dev` ·
`project-docs` · `upsum`

`spark-steering` will be missing. That's correct, and the next section explains
why.

Carrying the pack costs about 1,400 tokens a session — that's the eight
one-line descriptions, which is all Claude holds until a skill actually fires.
The full instructions load only when one is needed. (Measured 2026-08-05 on upstream Dovetail with
`claude plugin details dovetail`, which will tell you the current number.) This
fork adds two descriptions and the session-start hook's text, about 2,400
characters; it has not been re-measured.

### Codex

Run `/skills`, or type `$`, from the Dovetail checkout. You should see all ten
skills. Codex uses the source folders through `.agents/skills/`, so each skill's
name and instructions are the same files Claude Code receives.

`$spark-steering` remains explicit-only. It is visible in Codex's skill picker,
but its Codex policy prevents automatic matching; type `$spark-steering` when
you want it. `upsum` may be started by the agent when you ask or a workflow
calls for it.

## Using them

**Eight of them run on their own.** You don't need to remember any names. In
Claude Code or Codex, say what you're doing and the matching skill loads itself.

| Say something like | What kicks in |
|---|---|
| "write me a prompt for a summarizer" | `prompt-engineering` + `hypershot-protocol` |
| "send a few agents to look into this" | `subagent-composition` |
| "is this claim actually true?" | `judge-composition` |
| "does this design hold up, really?" | `self-play` |
| "turn this into a skill I can reuse" | `better-skill-creator` |
| "close this session" / "hand this off" | `upsum` |

**One needs explicit invocation** because it would be noisy if it ran on every
matching request:

| Workflow | Claude Code | Codex |
|---|---|---|
| Diagnose the missing SPARK axis before installing a fix | `/spark-steering` (often `/lexideck-dovetail:spark-steering`) | `$spark-steering` |

Claude Code hides these two from its automatic skill list; typing the command
loads them normally. Codex keeps them visible in `/skills` but uses
`agents/openai.yaml` to reject implicit invocation, so typing the `$` name is
still required.

The reason is that both would be annoying if they volunteered. A "what's
actually missing here?" check that pipes up every turn is a tax on every turn.
A session-closing ceremony that fires by itself runs on every throwaway chat.
So you decide when. (Claude Code behavior confirmed on CLI 2.1.214.)

## The ten skills

| Skill | What it's for |
|---|---|
| [prompt-engineering](skills/prompt-engineering/SKILL.md) | Writing instructions that are clear enough to follow. Structure over magic words. |
| [hypershot-protocol](skills/hypershot-protocol/SKILL.md) | Showing the *shape* of a good answer without accidentally giving away the content. |
| [subagent-composition](skills/subagent-composition/SKILL.md) | Handing a job to a helper agent so what comes back is actually useful. |
| [judge-composition](skills/judge-composition/SKILL.md) | Setting up impartial judges to check a claim, including your own. |
| [self-play](skills/self-play/SKILL.md) | Testing an idea fairly when your own opinion of it can't be trusted. |
| [better-skill-creator](skills/better-skill-creator/SKILL.md) | Building a skill, then finding out whether it actually helped. |
| [upsum](skills/upsum/SKILL.md) | Keeping a record a later reader can pick up: a log that never forgets and a summary that fades on purpose. Runs when you ask or a workflow calls for it. |
| [project-dev](skills/project-dev/SKILL.md) | Building a project in four judged stages, so the build cannot quietly drift from what was decided. |
| [project-docs](skills/project-docs/SKILL.md) | Keeping each project document to one job, so plans, results and handoffs stay apart. |
| [spark-steering](skills/spark-steering/SKILL.md) | Finding what's really missing before you install a fix. **Invoke explicitly:** `/spark-steering` in Claude Code or `$spark-steering` in Codex. |

Roughly in order of use: write the instructions, hand the work off, check what
comes back, close out the session.

They're meant to hold together. Each one is useful alone, and each one's weak
spot is another one's job.

## What's in here

You don't need this repo to use the Claude Code plugin. For Codex, use the
checkout directly or run the Codex installer above. It's here if you want to
read or change the shared source skills.

Every skill lives in `skills/<name>/`. That's it: no submodules, no pins, no
sync step. A plain `git clone` gives you the whole thing.

[`docs/provenance.md`](docs/provenance.md) records where each skill came from.
[`RELEASE-NOTES.md`](RELEASE-NOTES.md) has the history, including why the pack
used to be built out of eight separate repos and why it isn't any more.
[`docs/release-integrity.md`](docs/release-integrity.md) is what you can check
about a release you received, and what it does not yet establish.

To check nothing is broken after an edit:

```bash
bash scripts/test-skills.sh
```

That's two different checks with one command. The *static* half reads the files
on disk — every skill has a `SKILL.md`, its name matches its directory, nothing
is missing from the install list, no body carries the one character sequence
that makes a skill load as nothing. It needs no Claude and touches nothing, so
you can run it on its own:

```bash
bash scripts/test-skills.sh --static
```

The *live* half actually installs the pack and opens a session per skill, which
is the only way to catch a skill that resolves but whose body never arrives.
Static passing tells you the pack is shaped right; only the live half tells you
a skill loads. CI runs the static half and never the live one.

The live half installs into a scratch `CLAUDE_CONFIG_DIR` rather than your own.
It proves that redirect took effect before it writes anything, and exits 2
without running rather than touching your real `~/.claude` when it cannot.

If you're on WSL with Claude installed on the Windows side, the paths have to be
converted before that CLI can read them, and which conversion depends on what
your `claude` actually is rather than on your OS. That conversion is done for
you; whether a full live run then completes on WSL is not something anyone has
checked yet. To see what it would use, without running anything:

```bash
bash scripts/test-skills.sh --plan
```

It prints the plan and stops. It needs `claude` on your `PATH` to have something
to plan for, and it doesn't install, launch or write anything.

The Codex bridge has its own local check:

```bash
bash scripts/test-codex-skills.sh
```

It verifies that all ten `.agents/skills` entries resolve to the shared source
folders, that `$spark-steering` stays explicit-only, and that the
Codex installer makes a disposable copy. It does not invoke a Codex model, so a
passing result establishes discovery and installation shape—not model behavior.

## Honest bits

Things worth knowing before you rely on this:

- **Only tested on Windows.** The plugin install was run for real on Claude Code
  CLI 2.1.214, Windows 10, and every skill loaded. Nobody has tried macOS or
  Linux yet, so there may be traps this machine can't see. One narrow exception,
  so it isn't mistaken for more than it is: `scripts/test-skills-paths.sh` and
  `test-skills.sh --plan` were run in a Linux userland (WSL 2.6.3.0,
  Ubuntu-24.04) on 2026-08-06 and pass there. That exercises the path decision
  and nothing else — no plugin was installed and no skill was loaded on Linux.
- **The hooks are tested by pipe tests, not yet in a live install.**
  `scripts/test-hooks.py` runs each hook through its wrapper with a test event
  (14 tests, Windows with Git Bash, 6 December 2026). The plugin itself has not
  yet been installed from this repository and run in a fresh session.
- **The evidence-first result is one practice study.** One model, one invented
  framework, 60 twin pairs, judged by Claude models. It shows an instruction
  was enough there; it is not a result across models.
- **A skill that loads isn't proof of a skill that works.**
  `scripts/test-skills.sh` checks that each skill reaches the session. It can't
  check whether Claude then does anything differently.
- **Nobody has measured that these ten work better together than apart.** The
  case for that is an argument about how they fit, not a result.
- **`prompt-engineering` and `hypershot-protocol` aren't ours.** They're
  [Matthew Murphy's](https://github.com/gusthemole) Lexideck curriculum, boiled
  down into something you can install.
- **`spark-steering` points at material kept elsewhere.** Its `references/`
  cite a 373-item corpus that isn't in this repo, so those links won't open.
- **`upsum`'s design hasn't been measured either.** Its additions follow the
  evidence in `docs/upsum/evidence.md`, but nobody has run it long enough to know
  whether it keeps a growing record honest.

**If the install fails on Windows** with `fetch-pack: invalid index-pack
output`, that's a path length limit, not a network problem. Run this once and
try again:

```bash
git config --global core.longpaths true
```

(One skill carries deep test files. Its longest path is 136 characters, leaving
62 to spare under a default `~/.claude` — a long username or a deep
`CLAUDE_CONFIG_DIR` uses that up. Measured 2026-08-05; re-measure rather than
trusting the number.)

## Credits

Dovetail and six of its skills are by **[OpenCnid Labs](https://github.com/OpenCnid)** (Cnid); this fork starts from Dovetail commit `356c096` (4 September 2026). `project-dev`, `project-docs`, the hooks and the judge-composition additions are by Matthew Murphy (Lexideck Technologies), written with Claude.


The prompt-engineering toolkit and the hypershot technique are
**[Matthew Murphy's](https://github.com/gusthemole)** Lexideck curriculum. The
idea that a variable's name can carry its own instructions is his.

The SPARK axes come from [arXiv:2508.01581](https://arxiv.org/abs/2508.01581).
The Claude Code behaviour these skills describe is Anthropic's, documented at
[code.claude.com/docs](https://code.claude.com/docs).

## License

[CC BY 4.0](LICENSE.md) © OpenCnid Labs; additions © Matthew Murphy, Lexideck Technologies. Each skill also carries its own
license in its own folder.

---

<div align="center">
<sub>Cut to fit. No glue.</sub>
</div>
