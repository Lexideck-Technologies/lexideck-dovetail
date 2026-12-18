# Credits

Credits for the Lexideck Dovetail version of this skill. The licence is in `LICENSE.md`.

## The concept

The upsum concept is Matthew Murphy's, from Lexideck's working practice: append everything, then summarize at a resolution that decays with age, so the word count stays honest.

## Original skill

OpenCnid Labs wired the concept into a skill and wrote the checks ([cnidrs/upsum](https://github.com/cnidrs/upsum), now part of Dovetail).

## Changes in Lexideck Dovetail

- 0.5.1: generalized to any record a later reader picks up, adding the held items, footing marks and the check before adopting. The evidence behind those additions is in `docs/upsum/evidence.md`.
- 18 December 2026: `scripts/checks.py` separates a check's declared scope from blindness, so exit 0 is reachable, and counts a file as fenced only when it has a fence line; tested by `scripts/test-upsum-checks.py`. The lineage section moved here from `SKILL.md`, and design notes moved to `docs/upsum/design-notes.md`.
