# Why upsum is shaped the way it is

Lexideck Dovetail 0.5.1 generalized `upsum` from a session-close ceremony to any record a later reader picks up. This note lists the evidence behind each part, and says where there is none. It comes from two bounded reviews run on 6 December 2026: one of research on summary-based memory for language-model agents, one of handoff practice in software, medicine and intelligence analysis.

Many of the 2026 sources are preprints, several read at abstract level only. Treat the strength labels below as the reviewers' reading, not as settled science.

## Well supported

**Keep the originals, not only the summary.** Memory built from summaries alone does much worse on exact recall than summaries with searchable originals (Packer et al., *MemGPT*, 2023: 32 to 39% against 67 to 93% on deep retrieval; Wu et al., *LongMemEval*, ICLR 2025). A memory that keeps a conclusion but drops its basis could not recover from planted errors, while one that kept the source at the same size could (Kwon, *Reclaim Evaluation*, 2026 preprint). In upsum this is the append-only record and the rule that the replaced summary stays recoverable.

**Hold lasting items outside the part that fades.** Three independent 2026 preprints found that summarizing an agent's context drops constraints, rules and prohibitions at high rates, and more with each round; pinning them, or extracting and re-appending them, restored retention to 90 to 100% where tested (*Lost in Context Compaction*; *Governance Decay*; *The Compaction Cliff*). Instructions about how to work were dropped about six times more often than specifications of what to build, because nothing else on disk restates them (Salle et al., *Benchmarks Are Surprisingly Compaction-Friendly*, 2026 preprint). In upsum this is step 2, and in a `project-docs` project, the documents that hold those items.

**Write "done" from artifacts.** People recall a small fraction of a conversation a week later, and agent work reports often overstate success; Anthropic's guidance for long-running agents ties progress to a log, a feature list and git checkpoints (*Effective harnesses for long-running agents*, 2025). In upsum this is the rule that Did comes from the diff.

**Keep the record that loads every session short.** Long or padded context degrades use (Liu et al., *Lost in the Middle*, 2023; vendor guidance on memory files). In upsum this is the fixed budget.

## Supported, with weaker evidence

- **Separate observed, reported and inferred.** Codified in intelligence analysis (ICD 203). Repeated rewriting is shown to flatten hedges and drop attribution (Ghafouri and Ferrara, *Lost Before Translation*, 2026 preprint, one model). No tested mitigation was found; upsum's footing marks are the obvious one.
- **Carry forward what is open, with owners.** Structured medical handoffs reduced errors (I-PASS, nonrandomized), and the forward-looking "if this, then that" content is the first to erode. No study isolates the written field.
- **Re-derive from the whole record rather than patching the last summary.** Patching a running summary keeps detail but drifts; re-deriving holds together better (Chang et al., *BooookScore*, ICLR 2024, abstract).

## Untested

- Detail that fades with age, compared with flat compression or tiered retention. The design exists in several systems; no comparison was found.
- A fixed budget against a growing one over many cycles.
- A check of the new summary against the record before adopting it. Practiced, not evaluated.
- Whether a correction survives repeated summarization when it is held explicitly.

These are the parts of upsum that rest on practice rather than measurement.
