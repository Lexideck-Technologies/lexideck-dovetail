# project-dev: why the stages and the judges exist

Moved from `skills/project-dev/SKILL.md` on 18 December 2026. The rules this reasoning produced are the skill's design rules; this file keeps the reasoning.

Present-day models, Claude included, have a known behavior: under pressure to finish, a model can drift from the decided design without saying so, drop a feature and explain the gap away, or let a benchmark show what was hoped instead of what was built. The judges guard against that behavior. They are a check on a pattern, not an accusation against the agent doing the work.

The guard has to stay out of the work's way. A gate that blocks running code, or a panel after every edit, makes the work impossible and calls that safety. That is the same failure in another form. So the design is "ironclad, not foolproof": few gates, each one hard to fool, none that stops the builder from working.
