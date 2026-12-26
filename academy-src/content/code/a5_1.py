import numpy as np

def softmax(s):
    e = np.exp(s - s.max(axis=-1, keepdims=True))     # subtracting the maximum avoids overflow
    return e / e.sum(axis=-1, keepdims=True)

def attention(Q, K, V, causal=False):
    """Scaled dot-product attention, one head."""
    scores = Q @ K.T / np.sqrt(K.shape[-1])
    if causal:                                        # a word may not look into the future
        scores = np.where(np.tri(*scores.shape, dtype=bool), scores, -np.inf)
    weights = softmax(scores)
    return weights @ V, weights

rng = np.random.default_rng(0)
n, d = 5, 8                                           # five words, eight numbers for each
x = rng.normal(size=(n, d))
WQ, WK, WV = (rng.normal(size=(d, d)) / np.sqrt(d) for _ in range(3))
out, w = attention(x @ WQ, x @ WK, x @ WV, causal=True)

print(w.round(2))
print("every row sums to 1:   ", np.allclose(w.sum(axis=1), 1))
print("nothing from the future:", np.allclose(np.triu(w, 1), 0))
print("shape in, shape out:   ", x.shape, out.shape)
