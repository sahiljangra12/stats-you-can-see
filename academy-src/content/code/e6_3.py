# How many different words are there? The honest way remembers all. The other one remembers 64 small numbers.
import re, hashlib
words = re.findall(r"[a-z]+", open("alice.txt").read().lower())
def coin(w): return int(hashlib.sha256(w.encode()).hexdigest()[:15], 16)             # 60 coins. The same word always throws the same ones
def guess(stream, b):
    m = 2 ** b; best = [0] * m
    for w in stream: x = coin(w); j = x % m; best[j] = max(best[j], 61 - b - (x >> b).bit_length())      # how many heads in a row, plus one
    e = .7213 / (1 + 1.079 / m) * m * m / sum(2. ** -z for z in best); empty = best.count(0)
    return m * np.log(m / empty) if e < 2.5 * m and empty else e
print(f"{len(words):,} words, really different: {len(set(words)):,}\n\nnumbers to remember    estimate    off by    usual error")
for b in (4, 6, 8, 10): g = guess(words, b); print(f"{2 ** b:19,d} {g:11,.0f} {g / len(set(words)) - 1:+9.1%} {1.04 / 2 ** (b / 2):14.1%}")
big = [f"visitor {i}" for i in range(200000)]; print(f"\n200,000 visitors, 1,024 small numbers: {guess(big, 10):,.0f}. The same ones once more: {guess(big + big[:50000], 10):,.0f}")
