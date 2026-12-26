# why divide by the square root of d? an experiment with random queries and keys
def effective_words(w):
    """1 = looks at a single word, 10 = spreads evenly over all ten."""
    return np.exp(-(w * np.log(w + 1e-300)).sum(axis=-1)).mean()

rng = np.random.default_rng(1)
print("    d   spread of q·k   words used, raw   words used, scaled   learning signal, raw")
for d in (4, 16, 64, 256, 1024):
    q, K = rng.normal(size=(2000, 1, d)), rng.normal(size=(2000, 10, d))
    s = (q * K).sum(-1)
    raw, scaled = softmax(s), softmax(s / np.sqrt(d))
    grad = (raw * (1 - raw)).mean()                   # slope of a weight in its own score
    print(f"{d:5d} {s.std():12.1f} {effective_words(raw):16.2f} {effective_words(scaled):19.2f} {grad:20.4f}")
