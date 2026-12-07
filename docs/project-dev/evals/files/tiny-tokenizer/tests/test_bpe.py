from src.bpe import train, encode, decode

def test_round_trip():
    data = b"the cat sat on the mat " * 20
    m = train(data, 300)
    assert decode(encode(data, m), m) == data
