# Self-play records

Records the self-play findings cite. They are evidence, not instructions: the
skill in `skills/self-play/` does not need them to run.
[`../docs/FINDINGS.md`](../docs/FINDINGS.md) says what each run established and
cites these files by section.

## Files

| File | Kind | What it holds |
|---|---|---|
| `DOUBTS_WORKSPACE.md` | mirror | A design record whose keystone fell to an adversarial run (§11) and the blind 13-of-14 flat-Earth rejection test (§12.1). |
| `earth_figure_factbase.md` | mirror | The fact base on the figure of the Earth, built by three compilers blind to any dispute; the ground for §12.1 above. |
| `PRIMITIVE_ENCODING_AUDIT.md` | mirror | A codebase audit with five findings, two of them later withdrawn by the method's own probes. |
| `COMPLEXITY_CONVOCATION_VALIDATION.md` | mirror | The clean-room validation of a composition ceremony before it shipped. |
| `skill-body-accounts.md` | this repository's own | Dated accounts and measurements moved out of `skills/self-play/SKILL.md` on 18 December 2026. |
| `LICENSE.md` | licence | The MIT notice that covers the four mirrors. |

## Mirrors

The four mirrors are copied byte for byte from **cnidrs/trellis**
(https://github.com/cnidrs/trellis) at commit
`07bd7441e832aaa582a6d93e374c2e2334729830` (30 July 2026), so a claim and the
bytes it was written against travel together. That repository is deprecated, so
the copies here are the surviving record: on what a mirrored record says, the copy
here is the answer.

They are MIT-licensed, Copyright (c) 2026 OpenCnid, not CC BY 4.0. The full
notice is in [`LICENSE.md`](LICENSE.md) in this folder and in
[`skills/self-play/LICENSE.md`](../../../skills/self-play/LICENSE.md).

Never edit a mirror and never append to one: byte identity is the only reason to
copy rather than restate, and an edit ends it. Provenance lives on this page.
Each mirror's internal links point at the trellis layout, not this one, for the
same reason.

| File | Origin path | Bytes | Blob SHA (verified) |
|---|---|---|---|
| `DOUBTS_WORKSPACE.md` | `docs/architecture/DOUBTS_WORKSPACE.md` | 37,176 | `083aa8d5f3d383a34205e8f4c83cb2c1c97fd2b7` |
| `earth_figure_factbase.md` | `fixtures/doubts_workspace/earth_figure_factbase.md` | 36,651 | `854b3bedd12cf6405f53aba97b50f1362e6df780` |
| `PRIMITIVE_ENCODING_AUDIT.md` | `docs/product/epistemic-support/PRIMITIVE_ENCODING_AUDIT.md` | 16,903 | `710f73212edc85a6e210f21daeba151032c732fb` |
| `COMPLEXITY_CONVOCATION_VALIDATION.md` | `.claude/skills/complexity-convocation/VALIDATION.md` | 4,292 | `0c2c97f99536788c967802e8d136c165ff3a5054` |

Each SHA was verified against the blob GitHub reports for the origin path at that
commit (7 December 2026), and again after the move from
`skills/self-play/references/` to this folder (18 December 2026). Sizes are the
LF-normalised bytes as committed.

Check a mirror with its git blob SHA, not a file digest. The blob SHA is computed
over normalised content and is the same on CRLF and LF checkouts; a `sha256sum`
of a CRLF working copy differs with nothing changed.

```
git hash-object docs/self-play/records/{Mirrored_File}
```

Equal to the recorded SHA, or it is not the record.

`.claude/rules/prompt-authoring.md` from the same repository is not mirrored: it
is restated in [`../UPSTREAM-AGENTS.md`](../UPSTREAM-AGENTS.md), and no claim
cites it by rule number.
