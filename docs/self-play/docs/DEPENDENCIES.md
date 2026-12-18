# Dependencies

Contents: [Installing them](#installing-them) · [The dependency set](#the-dependency-set) · [Pins](#pins) · [What was not vendored](#what-was-not-vendored) · [Rules this skill depends on](#rules-this-skill-depends-on) · [Records that stayed behind](#records-that-stayed-behind) · [A rule the origin skill did not cite](#a-rule-the-origin-skill-did-not-cite)

Every skill, rule, and record `SKILL.md` names, where its pinned copy came from,
and what stops working without it.

**`vendor/` is a frozen snapshot.** Each `vendor/<name>/SKILL.md` is the copy
cnidrs/self-play carried at commit `492a29c`, when the skill moved into this
repository. It is not regenerated, not edited, not installed, and not an
authority over the skill it copies; the maintained skill is in `skills/<name>/`.
Its history is in [`docs/provenance.md`](../../provenance.md). Verify a copy
from `docs/self-play/` with:

```bash
sha256sum -c vendor/HASHES.txt
```

## Installing them

The Lexideck Dovetail plugin installs `self-play` and all four dependencies; see
the README Quick start. Do not copy `vendor/` into a skills directory: the copies
are stale and would install bare-named duplicates beside the plugin's skills.

**Reading a vendored copy does not open the gate; invoking an installed skill
does.**

## The dependency set

Read off `SKILL.md` by grep, not inherited from a list. Four skills, and nothing
else that a stranger would need to install.

| Skill | Role in this skill | What breaks without it |
|---|---|---|
| `prompt-engineering` | **Gate skill, hard.** Opens the gate for authoring player prompt bytes. | Player prompts get authored ungated. The skill's own § *Before you author a player prompt* becomes a sentence the repository does not honour. |
| `hypershot-protocol` | **Gate skill, hard.** The player prompt frame *is* a hypershot. | The frame reads as a template with odd naming instead of a contamination-control device, and filled-in examples creep back into player prompts — the exact leak the method exists to close. |
| `subagent-composition` | The **spawn gate** (§ *When to use*) and the **isolation ledger** (§ *The players*). | Two load-bearing claims lose their grounding: that a spawn is the expensive path, and that your reasoning does not cross into a player unless you put it there. Without the second, isolation is an assumption rather than a mechanism. |
| `judge-composition` | The clean-context principle this skill generalizes, and the source of the judging seats that score utility. | The judge seat (§ *The players*, Judge row) has no composition method behind it, and the run returns a verdict rather than a utility score. |

A held expectation needs no skill: `SKILL.md` § *The `## Ground` block carries
relevant context only* sends it to the run's pre-registration, outside every
path a player can read, and asks the collaborator only when the expectation
would change what a player is asked to do. `spark-steering` is not a
dependency.

## Pins

Frozen at `492a29c`. The last column names where each source lived upstream at that time.
The snapshot carries `spark-steering` because the skill named it at that
commit; it no longer does.

| Skill | SHA-256 (first 16) | chars | Vendored copy | Canonical authority |
|---|---|---|---|---|
| `prompt-engineering` | `D6F1BBCAD32693BC` | 5,805 | [`vendor/prompt-engineering/SKILL.md`](../vendor/prompt-engineering/SKILL.md) | The Lexideck Prompt Engineering Curriculum (Matthew Murphy). The `SKILL.md` is the deployed artifact, not the curriculum. |
| `hypershot-protocol` | `981BD9B0D92DAF8B` | 11,106 | [`vendor/hypershot-protocol/SKILL.md`](../vendor/hypershot-protocol/SKILL.md) | Same Lexideck lineage. |
| `subagent-composition` | `D6CAFF44BA55791A` | 16,967 | [`vendor/subagent-composition/SKILL.md`](../vendor/subagent-composition/SKILL.md) | [OpenCnid/subagent-composition](https://github.com/OpenCnid/subagent-composition) at `1b9ffd5`. |
| `judge-composition` | `3E563072EB5695AA` | 19,326 | [`vendor/judge-composition/SKILL.md`](../vendor/judge-composition/SKILL.md) | [OpenCnid/judge-composition](https://github.com/OpenCnid/judge-composition) at `de7446d`, which ships all thirteen records it cites in its own `references/` and is **canonical for its own skill and for those mirrored records**. Its design record originated in a now-deprecated repository; the mirrors **in `judge-composition` itself** are what remain of it. |
| `spark-steering` | `844DD833EF86DDED` | 5,633 | [`vendor/spark-steering/SKILL.md`](../vendor/spark-steering/SKILL.md) | [OpenCnid/spark-steering](https://github.com/OpenCnid/spark-steering) at `67cb3b6`, plus its `references/`, backed by a 373-primitive map of Claude Code surfaces kept with its research paper. |

Full hashes are in [`vendor/HASHES.txt`](../vendor/HASHES.txt), verifiable with
`sha256sum -c vendor/HASHES.txt`.

## What was not vendored

Only `SKILL.md` is vendored for each dependency, because that is the file
`SKILL.md` cited at `492a29c`. Two of the snapshot's skills carry more:

- `spark-steering/references/`: not vendored. The skill no longer cites
  `spark-steering`.
- `judge-composition/README.md`: not vendored.

## Rules this skill depends on

`SKILL.md` cites house rules that originated in another repository. Each is
restated portably here so the skill stands alone, and **every rule this skill
cites by number also ships here byte-for-byte**, extracted at commit `07bd744`
and verified by blob SHA. So each restatement below is checkable against its
source from inside this repository rather than taken on trust.

**This paragraph has been corrected twice, and both corrections are kept.** An
early version described the origin repository as private, so the restatements
were uncheckable. That was wrong and was replaced with live links to it. **The
links were wrong too**: that repository is deprecated and will be archived or
deleted, and a citation that depends on it resolving is a citation with an expiry
date. Mirrors replace the links.

**This repository is now canonical for this skill**, including for its copies of
the rules below. Nothing outside it wins on drift, because nothing outside it is
guaranteed to be there.

| Rule | Where it was cited | Disposition here |
|---|---|---|
| Measurement doctrine — instructions are specifications; a null needs a discriminating control; correctness is the whole score | § *When to use*, discipline 6, § *The cell that matters* | **Restated in full** at [`skills/self-play/references/measurement-bounds.md`](../../../skills/self-play/references/measurement-bounds.md). That file is what the skill cites. |
| The authoring gate — the two protocols run before the bytes | § *Before you author a player prompt* | **Restated in full** upstream in [`UPSTREAM-AGENTS.md`](../UPSTREAM-AGENTS.md) § *The authoring gate*. In this repository the gate is in the root [`AGENTS.md`](../../../AGENTS.md). |
| The positive-control duty — *a null result is meaningless until the experiment has demonstrated it can produce a positive one* | discipline 6 | **Restated verbatim in the discipline itself.** The origin citation is dropped; the sentence is load-bearing and now travels with the rule that uses it. |
| Ask-the-collaborator — put an underdetermined call to the collaborator rather than settling it with standing configuration | § *The `## Ground` block* | **Narrowed in the section.** A held expectation goes to the run's pre-registration; the collaborator is asked only when the expectation would change what a player is asked to do. The upstream form is carried in [`UPSTREAM-AGENTS.md`](../UPSTREAM-AGENTS.md). |

## Records that stayed behind

Two auto-memory entries were cited by the origin `SKILL.md`:
`project-corrosion-bound-critique` and `feedback-encoding-tracks-presentation`.

These are **unportable by construction and are not carried forward.** Auto-memory
does not cross the sub-agent boundary (see `vendor/subagent-composition/SKILL.md`
§ *The inheritance ledger*), so they were never available to a player in the
first place, and they are not available to anyone outside the machine that holds
them. The findings they recorded are written up with their addresses in
[`FINDINGS.md`](FINDINGS.md).

## A rule the origin skill did not cite

The origin repository's `composed-evaluators.md` (rule 17) appears in this
repository's build hand-off as a rule the skill depends on. Grepping the origin
`SKILL.md` for it returns nothing: the skill never cited it. It is therefore not
a dependency and nothing here restates it.
