# Credits

Credits for the Lexideck Dovetail fork of this skill.

## Original skill

**Judge Composition** by OpenCnid Labs (Cnid), licensed under Creative Commons Attribution 4.0 International (CC BY 4.0): https://creativecommons.org/licenses/by/4.0/. Original repository: https://github.com/cnidrs/judge-composition, carried into Dovetail (cloned from https://github.com/cnidrs/dovetail; formerly OpenCnid/dovetail). Lexideck Dovetail starts from Dovetail commit 356c096a21f1eed35659fea577c10f51d2970c13 (4 September 2026). The prose in this skill and in `references/` derives from that work; changes are listed below.

## Lexideck sources the skill rests on

- **The method.** Distilled from the judge-composition game, whose players were Cnid, Matthew Murphy and Claude (`references/thesis-and-provenance.md`, § Distillation).
- **Hypershot Protocol**, by Matthew Murphy (Lexideck Technologies). Step 2 builds each seat definition as a hypershot: invariant field names, free-variable values.
- **The Lexideck Prompt Engineering Curriculum, "Talking to AIs Effectively"** (nine parts) and **WonderPrompt** (WonderSuite 2.0), by Matthew Murphy. They reach this skill through the `prompt-engineering` skill, which Step 5 cites for the ground-block rule. That skill's own lineage is shared: its sections A to E and best practices 1, 3, 4 and 5 come from Murphy's curriculum and WonderPrompt; practice 6 and the master template are OpenCnid's. Full curriculum: patreon.com/c/LexideckTechnologies.
- **The four planes** (Emotional, Logical, Sensorial, Ethical), which name the registries every judge selects from, come from **Hyperplane Telemetry (E/L/S/H)**, by Matthew Murphy.

## Changes in Lexideck Dovetail

- 6 December 2026: headless seats (`scripts/seat_run.py`, Step 5 § Substrate: headless seats); the `evidence` and `changes` schema fields; the model-free verdict filter (`scripts/verdict_filter.py`, Step 7). Built by Matthew Murphy with Claude (Opus 5.5).
- 6 December 2026: `seat_run.py` takes `--project-root` (repeatable) and refuses a seat folder inside any of them, in place of a fixed path.
- 7 December 2026: rewrite for directness; J4 Proportion seat; the audit seat renumbered J5; `empty_objection` audit class; `published text` as a material `changes` value (schema and `verdict_filter.py`); evidence-first block in every seat; anchor shape and gate from the 6 and 7 December panels. Requested by Matthew Murphy, written with Claude (Opus 5.5).
- 7 December 2026: review fixes. The `SKILL.md` description is a quoted YAML string, so strict parsers load it. The body is tightened to 19,600 characters, under the ~19,900-character surviving prefix, and the four Step 4 design checks moved to `references/decision-rule-checks.md`. Counts corrected: eight failure modes in `references/README.md`, five seats in `references/registry-parameters.md`, the mirror total in `SKILL.md`. References to an unpublished framework removed from three mirrors (`PROGRAM_CONTEXT.md`, `COMPOSITION_FROM_PRIMITIVES.md`, `JUDGE_COMPOSITION_GAME.md`), with their blob SHAs updated and the edit recorded in `references/README.md`. Requested by Matthew Murphy, written with Claude (Opus 5.5).
