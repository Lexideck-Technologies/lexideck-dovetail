# Credits

Credits for the Lexideck Dovetail copy of this skill. Licence terms and the attribution requirement are in `NOTICE` and `LICENSE.md` beside this file.

## The method

The method is the work of **Matthew Murphy** (https://github.com/gusthemole), published as the Lexideck Prompt Engineering Curriculum, "Talking to AIs Effectively," a nine-part series. The curriculum teaches the method from novice to intermediate level; this skill compresses it for a reader already past that level. Full curriculum: https://www.patreon.com/c/LexideckTechnologies.

What comes from where:

- Sections A to E compress Parts 4 to 8, one to one and in the order Part 3 sets out.
- Best practices 4 and 5 come from Parts 1 and 9.
- Best practices 1 and 3 come from Murphy's WonderPrompt, the topological meta-prompt framework in WonderSuite 2.0, whose Purpose Mapping and Coherence Calibration they compress, rather than from the curriculum.
- Best practice 6 and the master template are by OpenCnid Labs, written in the curriculum's idiom rather than compressed from it.

## Original skill

**prompt-engineering** by OpenCnid Labs, licensed under Creative Commons Attribution 4.0 International (CC BY 4.0): https://creativecommons.org/licenses/by/4.0/. Canonical repository: https://github.com/OpenCnid/prompt-engineering.

Departures from the curriculum, omissions, and the decisions on them are recorded in the repository at `docs/prompt-engineering/DEVIATIONS.md` (<https://github.com/Lexideck-Technologies/lexideck-dovetail/blob/main/docs/prompt-engineering/DEVIATIONS.md>).

## Changes in Lexideck Dovetail

- 18 December 2026, from a skill audit: the Lineage section moved from `SKILL.md` to this file; placeholder containers tied to the hypershot-protocol skill's Rule E; master template slots renamed to state their sources; best practice 5 gains an acceptance test and a three-round stop; best practice 6 now writes expectations to the run's pre-registration. Written with Claude (Opus 5.5).
- 26 December 2026: best practice 6 updated to require prompts for another agent to be self-contained relative to the receiver's actual environment (separating self-containment from routing). Credit: **Cnid.rs** for identifying this change.
