# Credits

Credits for the Lexideck Dovetail fork of this skill.

## The technique

The hypershot, and the idea that a variable's name can carry its own generation rule, are the work of **Matthew Murphy** (Lexideck Technologies, https://github.com/gusthemole). They are part of his **Lexideck Prompt Engineering Curriculum**, which is the canonical authority on the technique. Full curriculum: patreon.com/c/LexideckTechnologies.

## Original skill

**Hypershot Protocol** by OpenCnid Labs (Cnid), licensed under Creative Commons Attribution 4.0 International (CC BY 4.0): https://creativecommons.org/licenses/by/4.0/. Original repository: https://github.com/cnidrs/hypershot-protocol (archived), carried into Dovetail at commit `3793e2cb2390bcc42b5861e4eeb1a28f9abc8b87` ([docs/provenance.md](https://github.com/Lexideck-Technologies/lexideck-dovetail/blob/main/docs/provenance.md)). That repository's README credited the technique to Matthew Murphy; the README did not travel with the skill, so this file carries the credit.

## Changes in Lexideck Dovetail

- 7 December 2026: this file, and a "What this license does not cover" section in `LICENSE.md`. Requested by Matthew Murphy, written with Claude (Opus 5.5). `SKILL.md` is unchanged from Dovetail.
- 18 December 2026, from a skill audit: Rule E (bind every variable), the fill test (mastery checklist item 6) and a placeholder notation line added; section 1 cut to its operating line; the Nexus Singularity Engine anecdote moved here (the Minimal frame, seeded before generation, stopped that engine's TTS output from generating bars of equals signs, because no ornament appeared in the frame) and the comparison notes of section 7 removed; Rule A restated as the invariance rule; the Ground blocks expectation rule now writes expectations to the run's pre-registration; the Mid-range example's slots renamed; the Minimal example's title slots and section 2's mid example given Rule E containers; the provenance link in this file now gives the repository URL, so it resolves in copies outside the repository. Written with Claude (Opus 5.5).
- 26 December 2026: `Ground blocks` updated with the parallel self-contained-relative-to-receiver-environment rule (separating self-containment from routing). Credit: **Cnid.rs** for identifying this change.
