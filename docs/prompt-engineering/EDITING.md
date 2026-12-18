# Editing prompt-engineering

Read this before changing `skills/prompt-engineering/SKILL.md`. Check every diff
against the six invariants below. The register they come from, with the reasons
and rulings, is [`DEVIATIONS.md`](DEVIATIONS.md).

1. **Boundary occupancy.** The `Core axiom` blockquote stays the first body line
   under the title, and `## Lineage` stays the last section; they hold the two
   positions the skill's own §E names as strongest. *Check: does the diff add
   content above the axiom or after `## Lineage`?* If yes, it is a swap: state the
   case for moving the axiom or the credit. This also applies to appending licence
   text to `## Lineage`; the skill's `LICENSE.md` and `NOTICE` carry it instead.

2. **The A to E mapping.** Sections A to E map one to one, in order, onto
   curriculum Parts 4 to 8, as `## Lineage` states. *Check: does the diff reorder,
   merge, split, rename, or renumber any of A to E?* A new toolkit element goes
   outside the A to E sequence and is marked as a house addition.

3. **Prelude ratio.** This skill loads before every prompt-authoring session,
   always alongside `hypershot-protocol`, so its bytes are paid ahead of the work.
   *Check: does the diff push the file toward `hypershot-protocol`'s size?* Fund
   each addition with a deletion.

4. **One frame, not a gallery.** *Check: does the diff add a second fenced
   template under `## The master template`?* A second template turns the
   hypershot into a few-shot set.

5. **Non-dischargeability.** The skill is a grammar that stays live for the
   session. *Check: does the diff add a terminating numbered sequence or a
   checklist an agent could mark done?* A repair lens phrased as an ongoing read
   is fine.

6. **Description budget.** Skill descriptions share a budget of roughly 8,000
   characters across installed skills, and overflow drops descriptions silently.
   *Check: does the diff raise the description's length?* If so, name which
   skill's description it would evict. Measure the installed total before any
   description edit, and use that figure rather than a recorded one. The
   recorded measurements are in `DEVIATIONS.md` § *Invariants: origin record*.

Record any departure from the curriculum in `DEVIATIONS.md` in the same change.
