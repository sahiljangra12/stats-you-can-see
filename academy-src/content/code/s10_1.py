import numpy as np
rng = np.random.default_rng(1)

def neighbours(n):
    """Shuffle n decks. In what share do two cards of the same rank lie side by side?"""
    decks = rng.permuted(np.tile(np.arange(52) % 13, (n, 1)), axis=1)
    return (decks[:, 1:] == decks[:, :-1]).any(axis=1)

print("  decks    share    give or take")
for n in (100, 1_000, 10_000, 100_000):
    x = neighbours(n)
    print(f"{n:7,d}   {x.mean():.4f}   {1.96 * x.std() / np.sqrt(n):.4f}")

# A question whose answer is known, to check the method: does no card lie in its old place?
fixed = (rng.permuted(np.tile(np.arange(52), (100_000, 1)), axis=1) == np.arange(52)).any(axis=1)
print("\nno card in its old place:", round(1 - fixed.mean(), 4), "  exact:", round(np.exp(-1), 4))
