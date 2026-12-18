# References

| File | Question it answers | When to read it |
|---|---|---|
| [`measurement-bounds.md`](measurement-bounds.md) | What may a run measure, and what makes a result a finding? | Before choosing the shape of a run, and again before reporting a number. |
| [`discipline-cases.md`](discipline-cases.md) | How does a control span an axis, and how is subtle ground truth built? | When designing controls (discipline 6) or ground truth for a subtle effect (discipline 10). |
| [`ground-block-failure.md`](ground-block-failure.md) | What belongs in a `## Ground` block, and where does an expectation leak? | When composing a ground block, or when a run's independence is questioned. |
| [`RUNBOOK.md`](https://github.com/Lexideck-Technologies/lexideck-dovetail/blob/main/docs/self-play/docs/RUNBOOK.md) (repository) | What does each move look like in practice, and where does it go wrong? | The first time you run a search, and when a run returns something you cannot read. |

The mirrored records the findings cite are in `docs/self-play/records/` in the
Lexideck Dovetail repository. No step of a run needs them.
