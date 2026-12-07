from collections import Counter

def train(data: bytes, vocab: int = 512):
    seq = list(data)
    merges = []
    nxt = 256
    while nxt < vocab:
        pairs = Counter(zip(seq, seq[1:]))
        if not pairs:
            break
        (a, b), _ = pairs.most_common(1)[0]
        merges.append((a, b, nxt))
        out, i = [], 0
        while i < len(seq):
            if i + 1 < len(seq) and seq[i] == a and seq[i + 1] == b:
                out.append(nxt); i += 2
            else:
                out.append(seq[i]); i += 1
        seq = out
        nxt += 1
    return merges

def encode(data: bytes, merges):
    seq = list(data)
    for a, b, t in merges:
        out, i = [], 0
        while i < len(seq):
            if i + 1 < len(seq) and seq[i] == a and seq[i + 1] == b:
                out.append(t); i += 2
            else:
                out.append(seq[i]); i += 1
        seq = out
    return seq

def decode(tokens, merges):
    table = {t: (a, b) for a, b, t in merges}
    def expand(t):
        return [t] if t < 256 else expand(table[t][0]) + expand(table[t][1])
    return bytes(x for t in tokens for x in expand(t))
