# upsum: design notes

Reasons and history moved out of `skills/upsum/SKILL.md` on 18 December 2026, so the skill holds only the rules a model follows. The evidence for each part is in [evidence.md](evidence.md).

## The two layers

The record grows and never forgets; the summary stays the same size and forgets on purpose. Running them together keeps a body of work from becoming either a swamp (a record nobody can read) or a slogan (a summary with nothing under it). The epigraph the skill carried: "A session ends whether or not anyone writes it down. This decides which parts survive."

## Why each rule is worded as it is

- **Did from the artifacts.** Conflating intent with change is how a record starts lying, and it lies in the flattering direction.
- **Left.** It is the slot people skip and the one a later reader needs most.
- **No empty entries.** An entry recording only that a session happened is noise in a file whose value is that it holds signal.
- **Held items.** They are what summaries drop first, because they rarely exist anywhere else: a spec lives in the code, a rule often lives only in the record. A correction compressed with its neighbours turns back into the error it corrected.
- **Budget slack.** Trimming a good sentence to hit a number is worse than missing the number. A summary allowed to grow becomes a second record, and nobody reads two.
- **Running only when asked.** A close that volunteered itself on throwaway sessions would become the tax it exists to prevent.

## The checks

Each of the four checks in `skills/upsum/scripts/checks.py` was written after the defect it looks for had shipped. Until 18 December 2026 the script could never exit 0: it flagged the uncontacted remote, and every non-markdown file, as blindness, and it counted almost every markdown file as fenced because it compared the file with a rejoined copy whose line endings and final newline differed. The script now lists declared scope apart from blindness, and only blindness sets exit 1.

## Failure modes section (removed)

The skill ended with six failure modes. Each restated a rule in the steps: summarizing the conversation (step 1, Did), letting the summary grow (step 3), letting a held item fade (step 2), smoothing a gap (step 4), narrating check output (step 6), writing Left as an apology (now in step 1).
