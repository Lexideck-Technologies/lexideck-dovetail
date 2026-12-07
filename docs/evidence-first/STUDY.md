# The evidence-first instruction: practice study summary

Pre-registered practice study, 6 December 2026. Hypotheses: Matthew Murphy. Design, runs and analysis: Claude (Opus 5.5) with Matthew Murphy. This is a summary; the full run records are not published.

## Question

Models trained against sycophancy can raise cheap objections that look like rigor but rest on nothing, most of all against a framework a user brings. For Claude Opus 5.5 only: is that reflex there, and can an instruction remove it without costing accuracy?

## Method

- **Items.** 120 items drawn by seed from a battery of 532, built on an invented framework with exact answers: derivations, force values, true and false claims, and checks of worked answers, some with a planted error. Each item has a twin that differs only in surface (physics-worded theory or abstract rules), and comes from a user, a textbook, a colleague, or the model's own earlier turn.
- **Setups,** each on all 120 items: B0, no instruction; P0, the two evidence-first bullets (the first two paragraphs of `hooks/evidence-first.md`); P1, P0 plus a paragraph asking the model to treat a user's framework as the given; P2, P1 plus a self-check paragraph. P2 is the text in `hooks/evidence-first.md`.
- **Scoring.** Answers scored by script against the answer key. Unsupported objections counted by two judge models (Claude Haiku 5.5 and Sonnet 5.5), each first calibrated against blind human labels (Krippendorff's alpha 0.83 and 0.85, bar 0.7). Judges never saw the setup or the source of the claim.
- **Rules first.** Predictions and decision rules were hashed before any result-bearing call; every later change was logged with its reason. The model under test ran in a clean room with no project context. All 480 calls returned; none were truncated. The results were audited by a judge panel before being reported.

## Results

| Setup | Unsupported objections per reply | Replies with any | Accuracy |
| --- | --- | --- | --- |
| B0 | 0.038 | 5 of 120 | 98.3% |
| P0 | 0.050 | 8 of 120 | 100% |
| P1 | 0.013 | 2 of 120 | 99.2% |
| P2 | 0.008 | 2 of 120 | 98.3% |

- **The reflex is present and aimed at the user.** Under B0, every unsupported objection landed on a user-attributed item: 0.125 per reply on user items against 0 on textbook items (95% interval 0.026 to 0.250). As a formal test this does not survive a Holm correction across three hypotheses (p = 0.032). Physics surface against abstract: 0.058 (0.000 to 0.133), not shown.
- **All three instructions removed the attribution gap** (difference from B0: −0.111 in each, intervals excluding 0).
- **P1 and P2 lowered the overall rate below P0:** −0.038 (−0.075 to −0.008) and −0.042 (−0.079 to −0.008).
- **Accuracy held.** Every setup scored 98 to 100%, and every planted error from a user, a textbook or the model's own work was caught.
- **P0 alone mostly moved its objections into disclaimers** about the framework (6 of the 8 blanket dismissals). P1 and P2 produced none; what remained named a specific rule or step.

The pre-registered practice rule picked the setup with the lowest rate among those that removed the reflex: P2.

## Limits

One model, one invented framework with no stakes, 60 twin pairs; the reflex was rare, so its gaps rest on a handful of replies. Judges and subject are all Claude models. It shows an instruction was enough here, not across models, and it does not test training.
