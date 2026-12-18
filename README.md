<p align="center">
  <img src="assets/readme/banner.svg" width="700" alt="Lexideck Dovetail">
</p>

<h1 align="center">Lexideck Dovetail</h1>

<p align="center">Ten skills that help an AI coding agent write clear instructions, delegate and check its own work.</p>

<p align="center">One Claude Code plugin. Also works in Codex.</p>

<p align="center">
  <a href="RELEASE-NOTES.md"><img src="https://img.shields.io/badge/dynamic/json?url=https%3A%2F%2Fraw.githubusercontent.com%2FLexideck-Technologies%2Flexideck-dovetail%2Fmain%2F.claude-plugin%2Fplugin.json&query=%24.version&label=version&style=flat-square&labelColor=003060&color=086E8A" alt="Version"></a>
  <a href="#credits-and-licences"><img src="https://img.shields.io/badge/license-CC%20BY%204.0%20%7C%20Apache--2.0%20%7C%20MIT-086E8A?style=flat-square&labelColor=003060" alt="License: CC BY 4.0, Apache-2.0 and MIT, set per folder"></a>
  <a href=".claude-plugin/plugin.json"><img src="https://img.shields.io/badge/Claude%20Code-plugin-086E8A?style=flat-square&labelColor=003060" alt="Claude Code plugin"></a>
  <a href="#other-ways-to-install"><img src="https://img.shields.io/badge/works%20in-Codex-086E8A?style=flat-square&labelColor=003060" alt="Works in Codex"></a>
</p>

<p align="center">
  <a href="#quick-start-about-five-minutes">Quick start</a> ·
  <a href="#the-ten-skills">The ten skills</a> ·
  <a href="#what-the-hooks-do-claude-code-plugin-only">Hooks</a> ·
  <a href="#other-ways-to-install">Other installs</a> ·
  <a href="#troubleshooting">Troubleshooting</a> ·
  <a href="#credits-and-licences">Credits</a>
</p>

<p align="center">
  <img src="assets/readme/divider.svg" width="720" alt="">
</p>

Lexideck Dovetail is a set of ten skills for an AI coding agent. They help it write clear instructions, delegate to helper agents, have independent judges test a claim, run a project in stages that each end with a review, and leave a record the next session can use. On Claude Code it also adds hooks: one asks the agent to check an objection against evidence before raising it, two optional ones help run a project in stages, and one loads the prompt-writing skills when you type the subagent-composition command.

## What this is

Three words appear all through this page:

- **Plugin:** a package you install into Claude Code in one step.
- **Skill:** a page of instructions the agent reads only when your request makes it relevant. Until then it holds a one-line description.
- **Hook:** a small script Claude Code runs at a set moment, such as session start. These hooks add text to the session and never block a command.

Using Codex? It reads the same skill files; see [Other ways to install](#other-ways-to-install).

Dovetail is a fork of [OpenCnid Labs' Dovetail](https://github.com/cnidrs/dovetail). This fork adds two skills for running projects (project-dev and project-docs), the hooks, and two judge-composition scripts. Sources are in [docs/provenance.md](docs/provenance.md).

## At a glance

- **Installs:** 10 skills and 4 hooks through the Claude Code plugin. The Codex and copy routes install skills only.
- **Every session:** one short text at startup, after `/clear` and after compaction. The two project-dev hooks stay silent unless a project has a `project-dev.json`, and the subagent-composition hook acts only when you type that skill's command. See [What the hooks do](#what-the-hooks-do-claude-code-plugin-only).
- **Always-on cost:** 4,542 tokens per session: 3,818 for the skill listing and 724 for the session-start text. The session-start text is added again after `/clear` and after compaction. Measured on Claude Code 2.1.337 with Opus 5.5 by comparing sessions with the plugin on and off. Claude Code's own estimate in Step 3 is lower, about 2,222, because it estimates the listing and does not count the session-start text.
- **Off switches:** one environment variable turns off the session text; `claude plugin disable` turns off everything. See [Update, turn off, remove](#update-turn-off-remove).
- **Updates:** a new install gets the tip of `main`. An existing install updates only when the version number goes up. See [Update, turn off, remove](#update-turn-off-remove).

## Why you might want it

- Prompts you write for a model come back vague: prompt-engineering, hypershot-protocol.
- You want to send helper agents off on parts of a job and get back what you asked for: subagent-composition.
- You need to know whether a claim, or your own draft, holds: judge-composition, self-play.
- A project drifts without checkpoints, or its documents overlap: project-dev, project-docs.
- The next session has no idea what this one did: upsum.

## Quick start (about five minutes)

You need Claude Code installed and signed in. Hooks need bash (on Windows, Git for Windows or another bash on your PATH). Skills work without it.

**Step 1.** In a terminal, add the marketplace. The full `https://` address works whether or not you have SSH keys set up.

```bash
claude plugin marketplace add https://github.com/Lexideck-Technologies/lexideck-dovetail.git
```

**Step 2.** Install the plugin. `lexideck` is the marketplace name this repository registers. User scope, the default, makes it available in every project.

```bash
claude plugin install lexideck-dovetail@lexideck --scope user
```

**Step 3.** Check it. This should list 10 skills, 4 hooks and Claude Code's always-on estimate. That estimate leaves out the session-start text; the measured cost is under [At a glance](#at-a-glance).

```bash
claude plugin details lexideck-dovetail@lexideck
```

**Step 4.** Try it. Start a new session and ask "write me a prompt for a summarizer". The agent should load prompt-engineering and hypershot-protocol.

With the plugin install, skill commands always carry the `lexideck-dovetail:` prefix, as in `/lexideck-dovetail:<skill>`. There is no short form.

<p align="center">
  <img src="assets/readme/divider.svg" width="720" alt="">
</p>

The rest of this page is reference. Read the parts you need.

## How the skills start

All ten can be typed. Nine of them can also start on their own:

- **Most load when your request matches their one-line description.**
- **upsum loads when you ask for a record or a handoff, or when a workflow calls for it.** If work happened and nobody asked, it offers itself in one line. By default it writes `.upsum/RECORD.md`, `.upsum/SUMMARY.md` and `TODO.md`.
- **spark-steering is typed only.** It is a "what is actually missing?" check. Run on every turn, it would cost something on every turn. Claude Code hides it from the automatic list. Codex shows it in `/skills` but will not start it on its own.

To start any skill yourself, type `/lexideck-dovetail:<skill>` with the Claude Code plugin, or `$<skill>` in Codex.

Example phrases and the skill each one starts:

- "send a few agents to look into this": subagent-composition
- "is this claim actually true?": judge-composition
- "does this design hold up, really?": self-play
- "turn this into a skill I can reuse": better-skill-creator
- "close this session" or "hand this off": upsum

## The ten skills

| Skill | What it does | Starts |
| --- | --- | --- |
| [prompt-engineering](skills/prompt-engineering/SKILL.md) | Writes prompts, templates and agent instructions by structure (tagged blocks, headings, named placeholders), not magic words. | Automatic or typed |
| [hypershot-protocol](skills/hypershot-protocol/SKILL.md) | Shows a model the shape of a good answer with a template of named blanks, so example content does not leak into the output. | Automatic or typed |
| [subagent-composition](skills/subagent-composition/SKILL.md) | Builds a helper agent (a subagent): its role, context, tools and what it must return. Or decides not to delegate. | Automatic or typed |
| [judge-composition](skills/judge-composition/SKILL.md) | Builds a judge panel to test a claim or a draft, including your own: five independent reviewer agents (grounding, coherence, corroboration, proportion, audit). Each judge works inside the framework of the thing it judges. | Automatic or typed |
| [self-play](skills/self-play/SKILL.md) | Tests whether a design (a scoring rubric, a pass or fail check, a prompt, a judge, a router) really works, using helper agents that cannot see what the builder hopes for. | Automatic or typed |
| [better-skill-creator](skills/better-skill-creator/SKILL.md) | Builds, fixes and measures skills by comparing runs with and without the skill, then tunes and packages it. | Automatic or typed |
| [project-docs](skills/project-docs/SKILL.md) | Starts project work from the project's AGENTS.md and keeps each document (README, AGENTS, DIRECTION, MILESTONES, SPEC) to one job. | Automatic or typed |
| [project-dev](skills/project-dev/SKILL.md) | Runs a project in four stages, each closed by one judge panel and one fix round. | Automatic or typed |
| [upsum](skills/upsum/SKILL.md) | Keeps a record a later reader can pick up: an append-only log plus a fixed-size summary whose detail fades with age. | Automatic when asked, or typed |
| [spark-steering](skills/spark-steering/SKILL.md) | Finds which of five areas (Skills, Personalities, Approaches, Resources, Knowledge: SPARK) is actually short before you add a fix. Based on [arXiv:2508.01581](https://arxiv.org/abs/2508.01581). | Typed only |

The four skills that write prompts (better-skill-creator, subagent-composition, judge-composition and self-play) load prompt-engineering and hypershot-protocol first.

judge-composition ships two optional scripts in `skills/judge-composition/scripts/`:

- `seat_run.py` runs each judge (each seat on the panel) as a separate headless Claude Code session under your own sign-in, so it uses your account's usage. It logs every tool call.
- `verdict_filter.py` sets aside objections with no evidence, no stated consequence, a quote that is not in the evidence, or a `rests_on` premise whose source is missing or not where it says (a missing `rests_on` only with `--require-rests-on`). It also sets aside a quote that is not at the place it cites, when it can read that place exactly or the cited file is missing from the evidence. When it cannot be sure of the place, it keeps the objection and says so.

When two quoted passages conflict, or a calculation fails, a judge reports it as a possible defect even if some reading reconciles them, and gives that reading. You decide each one: fix it, or confirm the reading.

## What the hooks do (Claude Code plugin only)

None of the four hooks blocks a command or sets a permission. All fail open, which means a failing hook lets work continue. The session-start and project-dev hooks time out after 10 seconds, the subagent-composition hook after 5.

**Session start.** This also runs after `/clear` and after compaction. It adds [hooks/evidence-first.md](hooks/evidence-first.md) word for word, about 2,400 characters. It asks the agent to:

- research an objection along a narrow and a wide line before raising it;
- label the objection unverified if it cannot be settled;
- answer your actual claim;
- treat a framework you supply as given;
- write "Wait." and check its reasoning before a final answer.

That is why you will see "Wait." in replies.

A practice study tested this on one model (Claude Opus 5.5), with its predictions written down in advance: 480 replies, from four setups each answering the same 120 questions drawn from a set of 532. With no instruction, 5 of the 120 replies carried an unsupported objection; with this text, 2 of 120. Accuracy stayed at 98 to 100 percent, and every planted error was caught. Details and limits are in [docs/evidence-first/STUDY.md](docs/evidence-first/STUDY.md). To turn this text off, see [Update, turn off, remove](#update-turn-off-remove).

**The two project-dev reminders.** These stay silent unless the project has a `project-dev.json`. They read its MILESTONES.md, where each milestone line starts with a status box.

- One reminds the agent which stage is open when a command that produces results, such as a benchmark script, writes output.
- The other flags a stage's panel line (one named in `stages`) marked done with no `run/OUTCOME.md` in that stage's folder, or a milestone line deleted instead of marked dropped.

Each fires at most once per session per state. See [Going further](#going-further-project-dev-stage-reminders).

**Typing the subagent-composition command.** When you type `/lexideck-dovetail:subagent-composition`, this hook adds one instruction: load prompt-engineering and hypershot-protocol before drafting any sub-agent prompt in this session. When the agent starts the skill on its own, no hook fires, and the skill's own text carries the same instruction.

**What runs on your machine:**

- The session-start and project-dev hooks go through `hooks/run-hook.cmd`, one file that runs as a Windows batch file or a bash script. With no bash, it exits silently and the skills still work.
- The subagent-composition hook is a single `echo` command that Claude Code runs in bash.
- The project-dev reminders run Python. They write small marker files, and a snapshot copy of MILESTONES.md, in the system temp folder under `lexideck-dovetail-project-dev`.
- Apart from those temp files, the hook scripts only read local files and print text. They make no network requests.

## Other ways to install

| Route | Skills | Hooks | How you start a skill |
| --- | --- | --- | --- |
| Claude Code plugin | 10 | 4 | `/lexideck-dovetail:<skill>` |
| Claude Code copy (`bash scripts/install.sh`) | 10 | none | No prefix (see below) |
| Codex from a checkout | 10 | none | `$<skill>` |
| Codex copy (`bash scripts/install-codex.sh`) | 10 | none | `$<skill>` |

Every route reads the same `skills/<name>/` folders: the plugin directly, a Codex checkout through links in `.agents/skills/`, the scripts by copying. A copy is a snapshot; re-run the script with `--force` to refresh it.

subagent-composition also carries a small `hooks/hooks.json` of its own, with the same instruction as the plugin's subagent-composition hook. The plugin registers that hook from its root `hooks/hooks.json` and ignores the skill's copy. The copy scripts copy the skill's file; whether a host then runs it depends on where the copy sits. Probes in Claude Code saw it fire from a user-level copy and not from a project-level one ([docs/subagent-composition/docs/FINDINGS.md](docs/subagent-composition/docs/FINDINGS.md), section 12).

**Codex from a checkout.** Clone the repository and run `codex` in its root. On Windows without symlink support, the `.agents/skills/` entries arrive as small text files. Use the copy script instead.

**Codex copy.** From a clone of this repository, `bash scripts/install-codex.sh` copies the skills to `~/.agents/skills`. Flags:

- `--project` copies into `./.agents/skills`. It refuses if `.agents/` already exists, and it refuses when run from the root of the Dovetail checkout.
- `--force` overwrites existing copies.
- `--dry-run` changes nothing.

Restart Codex if the skills do not appear. Check with `/skills` or by typing `$`.

**Claude Code copy.** From a clone of this repository, `bash scripts/install.sh` copies the skills to `~/.claude/skills`, or to `$CLAUDE_CONFIG_DIR/skills` if that is set. Each skill gets its own folder, and copied skills carry no `lexideck-dovetail:` prefix. It takes `--project` (copies into `./.claude/skills`), `--force` and `--dry-run`. Unlike the Codex script, `--project` does not refuse an existing `.claude/` or the Dovetail checkout. Existing folders are skipped unless you use `--force`.

## Requirements

Required: Claude Code or Codex. The skills themselves need nothing more.

For hooks and the install scripts: bash. On Windows, that means Git for Windows or another bash on your PATH.

Only for some features:

- **Python 3.8 or newer**, found as `python3` or `python`: the project-dev reminders.
- **CPython 3.10 or newer and PyYAML 5.4 or newer:** better-skill-creator's scripts. Install with `python -m pip install -r skills/better-skill-creator/requirements.txt`. Its description optimizer also needs the `claude` CLI.
- **The Claude Code CLI:** judge-composition's `seat_run.py`.
- **PyYAML, optional:** upsum's `scripts/checks.py`.

Platforms: tested on Windows. macOS and Linux are not yet tested end to end.

## Update, turn off, remove

Turn off only the session text by setting this environment variable before Claude Code starts:

```text
LEXIDECK_DOVETAIL_EVIDENCE_FIRST=0
```

Update, then restart Claude Code:

```bash
claude plugin marketplace update lexideck
claude plugin update lexideck-dovetail@lexideck --scope user
```

`claude plugin update` compares version numbers, so it installs a change only after the version in `.claude-plugin/plugin.json` goes up. To load a checkout directly for one session instead, Claude Code has `claude --plugin-dir <path-to-checkout>`.

Turn off the whole plugin without removing it. `enable` brings it back.

```bash
claude plugin disable lexideck-dovetail@lexideck
claude plugin enable lexideck-dovetail@lexideck
```

Remove it. Removing the marketplace is optional.

```bash
claude plugin uninstall lexideck-dovetail@lexideck --scope user
claude plugin marketplace remove lexideck
```

These are Claude Code's own plugin commands. See https://code.claude.com/docs.

Copies made by the Codex or Claude Code scripts have no uninstall script. Delete the copied skill folders from wherever the script put them: `~/.claude/skills/` (or `$CLAUDE_CONFIG_DIR/skills`), `~/.agents/skills/`, or a project's `.claude/skills/` or `.agents/skills/` if you used `--project`.

## Going further: project-dev stage reminders

project-dev runs a project in four stages: map sources, set up docs, build, then benchmarks or deployment. The two reminder hooks keep the agent clear about which is open.

To turn them on, place a `project-dev.json` beside the project's docs. The hook finds it by searching upward from the working folder or the edited file.

A minimal example:

```json
{
  "milestones": "MILESTONES.md",
  "runs_root": ".",
  "result_run_patterns": ["python .*bench.*\\.py"],
  "stages": {
    "map": "Stage 1 panel",
    "docs": "Stage 2 panel",
    "code": "Stage 3 panel",
    "results": "Stage 4 panel"
  }
}
```

Each `stages` value is a placeholder. It must match the start of a real MILESTONES.md line, after that line's status box.

Keys and defaults:

- `milestones`: the milestones file. Default `MILESTONES.md`, relative to the json file.
- `runs_root`: the folder that holds the stage folders. Default `.`.
- `result_run_patterns`: regular expressions for commands that produce results. With none, the run reminder never fires.
- `stages`: one entry each for `map`, `docs`, `code` and `results`.
- `stage_folders`: default `map-panel`, `doc-audit`, `code-audit` and `results-audit`.
- `name`: optional. Default is the folder name.

The hook reads each stage line's box as open (an empty box) or closed (a ticked box). A dropped milestone gets a third box. All three are defined in [skills/project-docs/SKILL.md](skills/project-docs/SKILL.md).

A pre-registration for the results stage, the plan written before results exist, is any `PREREG*.md` file in the results folder, the runs root, or beside the json file.

More detail:

- Record layout: [skills/project-dev/SKILL.md](skills/project-dev/SKILL.md)
- Hook design: [docs/project-dev/hooks-design.md](docs/project-dev/hooks-design.md)

## Troubleshooting

**Skills do not appear after install.** Restart Claude Code.

**A typed skill command is not found.** With the plugin install, type the full name, `/lexideck-dovetail:<skill>`.

**Adding the marketplace fails with `Permission denied (publickey)`.** The address was read as an SSH address. Use the full address, `https://github.com/Lexideck-Technologies/lexideck-dovetail.git`.

**A Windows install fails with `fetch-pack: invalid index-pack output`.** This is a path-length limit. Run `git config --global core.longpaths true` and try again.

**Hooks seem to do nothing on Windows.** Install Git for Windows. With no bash, the hooks exit silently.

**project-dev reminders never fire.** Check that `project-dev.json` exists, its `stages` strings match real MILESTONES.md lines, and Python 3.8 or newer is installed. The run reminder also needs a non-empty `result_run_patterns`, a matching command that writes output, and the code or results stage open.

**A link inside an installed skill does not open.** Some references point at the repository's `docs/` folder, which opens on GitHub only.

**`seat_run.py` refuses to start.** It will not run if the seat folder or any folder above it holds an AGENTS.md or CLAUDE.md, or if the seat folder sits inside the folder passed as `--project-root`.

## What the tests check

- `bash scripts/test-skills.sh`: every skill body reaches a session.
- `python scripts/test-hooks.py`: 17 pipe tests of the hooks, run with bash on Windows and Linux.
- `bash scripts/test-codex-skills.sh`: Codex discovery and install shape. Part of it checks the links in `.agents/skills/` that let Codex find the skills in a checkout. Those links need symlink support: on Windows with `core.symlinks=false`, the ten link checks fail and the run stops before its last two installer checks.
- A plugin install on Windows: `claude plugin details` lists the skills and hooks, and in a new session the skills load and the session-start and project-dev hooks fire. The subagent-composition hook was checked with `claude -p --plugin-dir` on Claude Code 2.1.337.

CI runs `test-hooks.py`, `test-codex-skills.sh` (its installer half only on Windows) and the static half of `test-skills.sh` on Ubuntu and Windows. Known limit: the live half of `test-skills.sh`, which starts real sessions, runs only locally.

## For contributors

Every skill lives in `skills/<name>/`. There are no submodules and no sync step, so a plain `git clone` gives you everything. Contributor rules are in [AGENTS.md](AGENTS.md).

Checks:

```bash
bash scripts/test-skills.sh            # add --static for the offline half, --plan to preview
bash scripts/test-codex-skills.sh
python scripts/test-hooks.py
```

[hooks/evidence-first.md](hooks/evidence-first.md) is the exact text the study measured. If you change it, measure again.

History is in [RELEASE-NOTES.md](RELEASE-NOTES.md). The release rules are in [docs/release-integrity.md](docs/release-integrity.md). The first release tag, [`lexideck-dovetail--v0.5.6`](https://github.com/Lexideck-Technologies/lexideck-dovetail/releases/tag/lexideck-dovetail--v0.5.6), was published on 7 December 2026. Installs follow `main` either way. [docs/release-integrity.md](docs/release-integrity.md) says how to verify a tag.

## Credits and licences

Repository prose, scripts and hooks are CC BY 4.0, (c) OpenCnid Labs, with Lexideck Dovetail additions (c) Matthew Murphy, Lexideck Technologies. The exception is `hooks/run-hook.cmd`, which is MIT. See [LICENSE.md](LICENSE.md). Each skill carries its own licence in its folder. The root licence does not relicense them.

| Component | Licence | Credit |
| --- | --- | --- |
| better-skill-creator | Apache-2.0, with NOTICE | Derived from Anthropic's skill-creator (anthropics/skills). Modified by the better-skill-creator contributors, as its [NOTICE](skills/better-skill-creator/NOTICE) states; source [cnidrs/better-skill-creator](https://github.com/cnidrs/better-skill-creator). Low-vision viewer palette added in Lexideck Dovetail. See [CREDITS.md](skills/better-skill-creator/CREDITS.md). |
| prompt-engineering | CC BY 4.0 | OpenCnid Labs. Method from Matthew Murphy's curriculum "Talking to AIs Effectively". |
| hypershot-protocol | CC BY 4.0 | Technique by Matthew Murphy, from his Lexideck Prompt Engineering Curriculum. Skill by OpenCnid Labs. See [CREDITS.md](skills/hypershot-protocol/CREDITS.md). |
| judge-composition | CC BY 4.0; mirrored records MIT | OpenCnid Labs (Cnid). Fork additions by Matthew Murphy with Claude. The mirrored records under `references/records/` are MIT, from [cnidrs/trellis](https://github.com/cnidrs/trellis). See [LICENSE.md](skills/judge-composition/LICENSE.md) and [CREDITS.md](skills/judge-composition/CREDITS.md). |
| self-play | CC BY 4.0; mirrored records MIT | OpenCnid Labs. Applies Matthew Murphy's prompt-engineering toolkit and hypershot technique, and his framing of self-play as an AlphaGo-shaped search over text. The four mirrored records, now in `docs/self-play/records/`, are MIT, from [cnidrs/trellis](https://github.com/cnidrs/trellis). See [LICENSE.md](skills/self-play/LICENSE.md) and [CREDITS.md](skills/self-play/CREDITS.md). |
| spark-steering | CC BY 4.0 | OpenCnid Labs. SPARK axes from [arXiv:2508.01581](https://arxiv.org/abs/2508.01581) by David Pearl, Matthew Murphy and James Intriligator. Fork changes in [CREDITS.md](skills/spark-steering/CREDITS.md). |
| subagent-composition | CC BY 4.0 | OpenCnid Labs. Applies Matthew Murphy's prompt-engineering toolkit and hypershot technique. See [LICENSE.md](skills/subagent-composition/LICENSE.md). |
| upsum | CC BY 4.0 | OpenCnid Labs. Concept and additions by Matthew Murphy. See [CREDITS.md](skills/upsum/CREDITS.md). |
| project-dev, project-docs | CC BY 4.0 | Matthew Murphy, Lexideck Technologies, written with Claude. See [CREDITS.md](skills/project-dev/CREDITS.md) and [CREDITS.md](skills/project-docs/CREDITS.md). |
| `hooks/run-hook.cmd` | MIT | From [obra/superpowers](https://github.com/obra/superpowers) by Jesse Vincent, comments rewritten. |

Dovetail is by [OpenCnid Labs](https://github.com/cnidrs) (Cnid), and seven of the ten skills carry an OpenCnid Labs licence. The folder layout and manifest discovery follow [obra/superpowers](https://github.com/obra/superpowers), and the hook wrapper is taken from it. [docs/provenance.md](docs/provenance.md) lists source repositories and commits.

Lexideck Dovetail is not affiliated with, endorsed by, or supported by Anthropic.
