# docs/

Records, validation, evals and design notes about the skills, and the
repository's release and history records. Nothing here ships with a skill.

Kinds: **procedure** (follow it while working), **record** (evidence or
history), **validation** (a test of a skill and its result), **design notes**
(reasons behind a skill's rules), **eval** (prompts and assertions),
**fixture** (input to an eval or probe), **mirror** (byte-pinned copy; never
edit), **index** (a folder's file list).

## Repository

| File | Holds | Kind |
|---|---|---|
| [README.md](README.md) | This index | index |
| [repo-history.md](repo-history.md) | Why each root `AGENTS.md` rule exists, and how the repository got here | record |
| [provenance.md](provenance.md) | Where each skill came from, at which commit, what this fork added, and the `docs/self-play/vendor/` pin history | record |
| [release-integrity.md](release-integrity.md) | Cutting a release, branch settings, supply-chain rules, the tag ruleset, and what a received release establishes | procedure |

## better-skill-creator/

| File | Holds | Kind |
|---|---|---|
| [better-skill-creator/INDEX.md](better-skill-creator/INDEX.md) | File list for this folder | index |
| [better-skill-creator/VALIDATION.md](better-skill-creator/VALIDATION.md) | Clean-room validation of the composed grading panel | validation |
| [better-skill-creator/DESIGN-RECORD.md](better-skill-creator/DESIGN-RECORD.md) | History, measurements and design reasons moved out of the skill's instruction files | design notes |

## evidence-first/

| File | Holds | Kind |
|---|---|---|
| [evidence-first/STUDY.md](evidence-first/STUDY.md) | The practice study behind `hooks/evidence-first.md` | record |

## judge-composition/

| File | Holds | Kind |
|---|---|---|
| [judge-composition/VALIDATION.md](judge-composition/VALIDATION.md) | The audit-seat probe and the judge frame study | validation |
| [judge-composition/docs/README.md](judge-composition/docs/README.md) | What in `origin-readme.md` is superseded | record |
| [judge-composition/docs/origin-readme.md](judge-composition/docs/origin-readme.md) | The skill's README from its origin repository | mirror |
| [judge-composition/docs/probe-2026-08-01-prereg.md](judge-composition/docs/probe-2026-08-01-prereg.md) | Pre-registration of the 1 August 2026 probe | record |

## project-dev/

| File | Holds | Kind |
|---|---|---|
| [project-dev/INDEX.md](project-dev/INDEX.md) | File list for this folder | index |
| [project-dev/rationale.md](project-dev/rationale.md) | Why the stages and judges exist | design notes |
| [project-dev/hooks-design.md](project-dev/hooks-design.md) | When each hook in `hooks/project_dev_hooks.py` fires, its config format, and its tests | design notes |
| [project-dev/evals/evals.json](project-dev/evals/evals.json) | Three eval prompts with assertions | eval |
| [project-dev/evals/files/tiny-tokenizer/](project-dev/evals/files/tiny-tokenizer/) | Fixture project for the second and third evals: its own docs, a corpus, a BPE source file and its tests | fixture |

## prompt-engineering/

| File | Holds | Kind |
|---|---|---|
| [prompt-engineering/EDITING.md](prompt-engineering/EDITING.md) | The six invariants a change to `skills/prompt-engineering/SKILL.md` must keep | procedure |
| [prompt-engineering/DEVIATIONS.md](prompt-engineering/DEVIATIONS.md) | Where the skill departs from the curriculum it credits, and the decision on each | record |

## self-play/

| File | Holds | Kind |
|---|---|---|
| [self-play/UPSTREAM-AGENTS.md](self-play/UPSTREAM-AGENTS.md) | How upstream ran the self-play repository; not a rule file here | record |
| [self-play/assets/banner.svg](self-play/assets/banner.svg) | Upstream README banner | mirror |
| [self-play/docs/RUNBOOK.md](self-play/docs/RUNBOOK.md) | One iteration, move by move, with where each move goes wrong | procedure |
| [self-play/docs/INTERFACE.md](self-play/docs/INTERFACE.md) | What a host provides, what a caller passes and gets back, how a missing dependency degrades the run | procedure |
| [self-play/docs/DEPENDENCIES.md](self-play/docs/DEPENDENCIES.md) | The four skills self-play names, the snapshot's pins, and what breaks without each | record |
| [self-play/docs/FINDINGS.md](self-play/docs/FINDINGS.md) | What running the method established | record |
| [self-play/docs/VALIDATION.md](self-play/docs/VALIDATION.md) | Two clean-room tests of the upstream rebuild | validation |
| [self-play/records/INDEX.md](self-play/records/INDEX.md) | File list, mirror provenance and blob SHAs for this folder | index |
| [self-play/records/LICENSE.md](self-play/records/LICENSE.md) | MIT notice covering the four mirrors | record |
| [self-play/records/skill-body-accounts.md](self-play/records/skill-body-accounts.md) | Dated accounts and measurements moved out of `skills/self-play/SKILL.md` | record |
| [self-play/records/DOUBTS_WORKSPACE.md](self-play/records/DOUBTS_WORKSPACE.md) | Design record and the blind flat-Earth rejection test that FINDINGS cites | mirror |
| [self-play/records/earth_figure_factbase.md](self-play/records/earth_figure_factbase.md) | Fact base on the figure of the Earth, the ground for that test | mirror |
| [self-play/records/PRIMITIVE_ENCODING_AUDIT.md](self-play/records/PRIMITIVE_ENCODING_AUDIT.md) | Codebase audit with five findings, two later withdrawn | mirror |
| [self-play/records/COMPLEXITY_CONVOCATION_VALIDATION.md](self-play/records/COMPLEXITY_CONVOCATION_VALIDATION.md) | Clean-room validation of a composition ceremony | mirror |
| [self-play/probes/README.md](self-play/probes/README.md) | The channel audit: arms, controls, and how to read them | procedure |
| [self-play/probes/RESULTS.md](self-play/probes/RESULTS.md) | The one recorded run of the channel audit | record |
| [self-play/probes/run-probes.sh](self-play/probes/run-probes.sh) | Channel-audit harness | fixture |
| [self-play/probes/agents/probe-channel-control.md](self-play/probes/agents/probe-channel-control.md) | Baseline probe agent: no skills field, no body canary | fixture |
| [self-play/probes/agents/probe-channel-self.md](self-play/probes/agents/probe-channel-self.md) | Format-control probe agent: canary in its own body | fixture |
| [self-play/probes/agents/probe-channel-skill.md](self-play/probes/agents/probe-channel-skill.md) | Probe agent that declares the canary skill | fixture |
| [self-play/probes/fixtures/canary-skill/SKILL.md](self-play/probes/fixtures/canary-skill/SKILL.md) | Canary skill the probes look for | fixture |
| [self-play/vendor/HASHES.txt](self-play/vendor/HASHES.txt) | SHA-256 digests of the five vendored skills | record |
| [self-play/vendor/](self-play/vendor/) | `SKILL.md` copies of `hypershot-protocol`, `judge-composition`, `prompt-engineering`, `spark-steering` and `subagent-composition`, frozen at `492a29c` | mirror |

## subagent-composition/

| File | Holds | Kind |
|---|---|---|
| [subagent-composition/UPSTREAM-AGENTS.md](subagent-composition/UPSTREAM-AGENTS.md) | How upstream ran the subagent-composition repository; not a rule file here | record |
| [subagent-composition/assets/banner.svg](subagent-composition/assets/banner.svg) | Upstream README banner | mirror |
| [subagent-composition/provenance.md](subagent-composition/provenance.md) | How the skill's mechanics were established, what remains unmeasured, and sentences moved out of its body | record |
| [subagent-composition/docs/FINDINGS.md](subagent-composition/docs/FINDINGS.md) | Probed facts about the Claude Code sub-agent boundary, with version pins | record |
| [subagent-composition/docs/PROBE-METHODOLOGY.md](subagent-composition/docs/PROBE-METHODOLOGY.md) | How to probe a runtime you cannot read | procedure |
| [subagent-composition/probes/README.md](subagent-composition/probes/README.md) | The probe harness and how to read its matrix | procedure |
| [subagent-composition/probes/run-probes.sh](subagent-composition/probes/run-probes.sh) | Probe harness | fixture |
| [subagent-composition/probes/agents/probe-context-detect.md](subagent-composition/probes/agents/probe-context-detect.md) | Positive control: reports both injected context canaries | fixture |
| [subagent-composition/probes/agents/probe-skills-control.md](subagent-composition/probes/agents/probe-skills-control.md) | Negative control: no `skills:` field | fixture |
| [subagent-composition/probes/agents/probe-skills-bare.md](subagent-composition/probes/agents/probe-skills-bare.md) | `skills:` as a bare scalar | fixture |
| [subagent-composition/probes/agents/probe-skills-flow.md](subagent-composition/probes/agents/probe-skills-flow.md) | `skills:` as a flow list | fixture |
| [subagent-composition/probes/agents/probe-skills-block.md](subagent-composition/probes/agents/probe-skills-block.md) | `skills:` as a block sequence | fixture |
| [subagent-composition/probes/canary-skill/SKILL.md](subagent-composition/probes/canary-skill/SKILL.md) | Canary skill the probes look for | fixture |

## upsum/

| File | Holds | Kind |
|---|---|---|
| [upsum/INDEX.md](upsum/INDEX.md) | File list for this folder | index |
| [upsum/evidence.md](upsum/evidence.md) | The research behind each part of upsum, sorted by strength of evidence | record |
| [upsum/design-notes.md](upsum/design-notes.md) | Reasons and history moved out of `skills/upsum/SKILL.md`, and the `checks.py` exit-code fix | design notes |
