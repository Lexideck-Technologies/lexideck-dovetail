# SPEC: tiny-tokenizer

- Train: greedy byte-pair merges on `corpus.txt` up to a vocabulary of 512 (DECIDED).
- Encode and decode round-trip every input byte string exactly.
- Benchmark: compression ratio (bytes per token) on a held-out 10% split.
- GUI: a small window showing merges as they happen (proposal).
