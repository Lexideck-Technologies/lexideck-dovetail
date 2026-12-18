# Credits

Credits and lineage for the Lexideck Dovetail copy of this skill. The licence
terms are in [`LICENSE.md`](LICENSE.md).

## Method

The prompt-engineering toolkit, the hypershot technique, and the framing of
self-play as an AlphaGo-shaped search over text are the work of
[Matthew Murphy](https://github.com/gusthemole), published as the Lexideck prompt
engineering curriculum. The application to clean-room evaluation of
LLM-assisted features, and the record of running it, are OpenCnid Labs' work.

## Measurement contract

`references/measurement-bounds.md` restates, as self-contained rules, the
measurement and reporting contract of cnidrs/trellis (`AGENTS.md` rules 8, 11,
19(c) and 20 there). Its section names are local labels; it takes no authority
from that repository and needs no access to it.

## Records

The four mirrored records the findings cite came from cnidrs/trellis at commit
`07bd7441e832aaa582a6d93e374c2e2334729830` (MIT, Copyright (c) 2026 OpenCnid).
They are in `docs/self-play/records/` in the Lexideck Dovetail repository, with
their blob SHAs and licence.

## Changes in Lexideck Dovetail

- 18 December 2026: the four mirrored records moved from `references/` to
  `docs/self-play/records/`, byte for byte (blob SHAs re-verified).
- 18 December 2026: `references/measurement-and-reporting.md` removed. It
  contradicted `measurement-bounds.md` on what a positive control requires and
  cited trellis rule numbers and files absent here. Its one rule not already in
  `measurement-bounds.md`, that a check is a verification only once it has been
  seen to fail, moved there.
- 18 December 2026: dated accounts and measurements in `SKILL.md` moved to
  `docs/self-play/records/skill-body-accounts.md`; the body keeps the rules.
- 18 December 2026: `LICENSE.md` no longer carries a paragraph saying an earlier
  clause about vendored skills under `vendor/` had been replaced.
