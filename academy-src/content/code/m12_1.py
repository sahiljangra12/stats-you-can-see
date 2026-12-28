import numpy as np, heapq
# How often each letter occurs in the lessons of this academy: 211,010 letters, counted in December 2026.
count = dict(zip("abcdefghijklmnopqrstuvwxyz", [17027, 3238, 5472, 7836, 27684, 4574, 3534, 12133, 13188, 136, 1666, 8273, 5170, 14184, 16743, 3720, 385, 12668, 15132, 20645, 5496, 2010, 5349, 704, 3868, 175]))
p = np.array(list(count.values())) / sum(count.values())
H = -(p * np.log2(p)).sum()
print(f"surprise of an e: {-np.log2(p[4]):.2f} bits, of a z: {-np.log2(p[25]):.2f} bits")
print(f"26 letters, all equally frequent: {np.log2(26):.2f} bits each. As they really are: {H:.2f} bits")

# Huffman, 1952: join the two rarest again and again. The way to each letter is its code.
heap = [(q, i, {c: ""}) for i, (c, q) in enumerate(zip(count, p))]; heapq.heapify(heap); i = 26
while len(heap) > 1:
    a, _, A = heapq.heappop(heap); b, _, B = heapq.heappop(heap)
    heapq.heappush(heap, (a + b, i, {**{c: "0" + s for c, s in A.items()}, **{c: "1" + s for c, s in B.items()}})); i += 1
code = heap[0][2]
print(f"yes or no questions needed: {sum(q * len(code[c]) for c, q in zip(count, p)):.2f} for each letter")
print("e:", code["e"], "  t:", code["t"], "  z:", code["z"])
