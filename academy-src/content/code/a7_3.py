# Write the numbers down with fewer digits. How many does one need?
def rough(a, bits, by_column):
    top = abs(a).max(0, keepdims=True) if by_column else abs(a).max(); n = 2 ** (bits - 1) - 1; return np.round(a / top * n) / n * top
print(f"bits    kilobytes    one scale for all    one scale for each column")
for b in (32, 8, 4, 3, 2):
    if b == 32: A = B = right(X, big)
    else: A, B = (right(X, [rough(big[0], b, c), big[1], rough(big[2], b, c), big[3]]) for c in (False, True))
    print(f"{b:4d} {(64 * 64 + 640) * b / 8 / 1000:12.1f} {A:18.0%} {B:24.0%}")
# One wild column spoils it for all, if they have to share a scale.
W = [a.copy() for a in big]; W[0][:, 5] *= 30; W[2][5] *= 1
print(f"\none column 30 times as large, 4 bits. Unrounded {right(X, W):.0%}, one scale {right(X, [rough(W[0], 4, False), W[1], rough(W[2], 4, False), W[3]]):.0%}, one for each column {right(X, [rough(W[0], 4, True), W[1], rough(W[2], 4, True), W[3]]):.0%}")
print(f"a model with 70 billion numbers: {70e9 * 16 / 8 / 1e9:.0f} gigabytes with 16 bits, {70e9 * 4 / 8 / 1e9:.0f} with 4")
