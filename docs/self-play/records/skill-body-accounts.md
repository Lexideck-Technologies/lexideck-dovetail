# Accounts moved out of the self-play skill body

On 18 December 2026 `skills/self-play/SKILL.md` was cut to the rules a model
follows while it runs. The dated accounts, measurements and anecdotes it carried
are kept here, each under the rule it supported. This is this repository's own
record, not a mirror.

## Contents

- Isolation: what a spawned player can reach (measured 2026-08-04)
- The isolation check the body used to ask for
- The run that bought the isolation rules (2026-08-04)
- Headroom (same run)
- Where the method's runs are recorded
- Dependencies
- Sound targets
- A possible defect is an engineering catch
- Synthetic data: the earlier paragraph

## Isolation: what a spawned player can reach (measured 2026-08-04)

Measured on Claude Code, 2026-08-04, not inferred: a spawned player receives the
full skills listing, sent twice per run, to parent and to worker, and can invoke
any installed skill. Given a task matching an installed skill's triggers and no
mention of skills in the prompt, a worker invoked the skill unprompted on 3 of 3
trials, its output carrying the skill's house format. A working-directory
`.claude/skills/` loaded too, as a project skill. Neither path needed prompting,
and neither was visible from inside the player.

The body then named four holes: settings sources (which control user and project
skill directories and skill-injecting hooks); the `Skill` tool; bundled skills,
which survived every other mechanism tried; and filesystem reads of the skills
directory, which defeat all the others alone. A player told to try fallbacks
reached for Read, then Grep, then Bash.

## The isolation check the body used to ask for

The body said: "Verify per run, from outside, on the player's own debug log:
attachment count zero, skill-tool count zero." The body did not say how to
produce that log or which fields to read, so the instruction could not be
followed as written on the `Agent` path. The per-run record for a headless
player is the one `skills/judge-composition/scripts/seat_run.py` writes:
`run.json` (`tools_at_start`, `outside_paths`) and `tool_log.jsonl` (every tool
call). The body now names that launch and those fields, and keeps the
output-side check (content fingerprint, and a canary where one can be planted)
for `Agent`-path players, which is the check
`docs/self-play/probes/run-probes.sh` already performs.

Sub-agent transcripts can be zero bytes, and a search over an empty file returns
a confident zero. That is why the check reads the player's returned message.

## The run that bought the isolation rules (2026-08-04)

A run's no-instruction control could reach both versions of the artifact under
test and returned the protocol's markers as if untutored. The run was void, and
nothing inside it could have said so.

## Headroom (same run)

In that run every artifact scored perfectly, the control included: parameterised
dispatch was already saturated, and one cheap bare-task trial would have shown it.

## Where the method's runs are recorded

The body named a water-chemistry claim, a comedy corpus, a codebase and a
flat-Earth argument as domains the same skeleton searches. Four recorded runs,
with their scope limits and the three occasions the method withdrew its own
findings, are in [`../docs/FINDINGS.md`](../docs/FINDINGS.md).

## Dependencies

The Lexideck Dovetail pack installs the skills self-play uses. What each one does
for self-play, and what breaks without it, was recorded when the skill stood
alone: [`../docs/DEPENDENCIES.md`](../docs/DEPENDENCIES.md).

## Sound targets

Discipline 7 (a degenerate case only appears against a sound target) was bought
by six probes that failed because their targets were defective.

## A possible defect is an engineering catch

A cold reader marked a planted overclaim "unclear". The author: "That's enough
for us to fix it." That is the case behind pre-registering "caught" as possible
defect or stronger.

## Synthetic data: the earlier paragraph

Before discipline 5 absorbed it, an unnumbered paragraph read: "Create synthetic
or mock data whenever testing or visualization needs inputs that are unavailable,
sensitive, or too narrow to span the property. Use discipline 10's blind
item-smith and independent key adjudication so the builder does not encode the
preferred verdict. Shape the data to cover distinct viewpoints, roles,
distributions, edge conditions, and plausible counterexamples; make those
differences legible in comparative visualizations. Label it clearly, preserve its
assumptions and seed or fixture when repeatability matters, keep it separate from
observed data, and treat the result as evidence about candidate behavior rather
than a claim about reality."
