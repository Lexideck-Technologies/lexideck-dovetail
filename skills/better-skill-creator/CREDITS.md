# Credits

Credits for better-skill-creator in Lexideck Dovetail. The Apache-2.0 attribution and the notice of
modification are in `NOTICE`; the licence text is in `LICENSE.txt`.

## Original skill

The "skill-creator" skill in the anthropics/skills repository (https://github.com/anthropics/skills),
copyright Anthropic, PBC, used under the Apache License, Version 2.0. `NOTICE` lists what was changed.

## Judge registries

The four-registry structure in `references/judge-registries.md` (Emotional, Logical, Sensorial,
Ethical) and the `registry.parameter/aspect` form come from the Lexideck Dovetail `judge-composition`
skill, which distils them from the four-judge basic model in the Trellis records. The tables in this
skill are its own, narrower vocabulary for grading statements about a run's outputs, and nothing here
loads or imports `judge-composition`.

## Panel validation

The composed grading panel was validated with the Lexideck Dovetail `self-play` protocol. The record
is `docs/better-skill-creator/VALIDATION.md` in the repository; the design history moved out of this
skill's instruction files is `docs/better-skill-creator/DESIGN-RECORD.md`.

## Plain language and hypershot evaluation

- 28 December 2026: `Creating a Skill` updated to require the ISO 24495-1:2023 plain language standard (relevant, findable, understandable, and usable on first read) and an explicit slot-evaluation instruction paired with every hypershot. Credit: **EagleEye** for suggesting the ISO 24495-1:2023 plain language standard.
