# What does more reading bring? And does it write, or does it copy?
print("characters read    bits a character, in new pages")
pts = []
for n in (1000, 4000, 16000, 64000, cut): b = bits(count(book[:n], 5), new[:6000], 5); pts.append((np.log(n), b)); print(f"{n:15,d} {b:20.2f}")
print("\nlooks back    of what it writes, stands word for word in the book (pieces of 20 characters)")
for k in (2, 4, 7, 10, 14):
    T = count(book, k); s = write(T, k, 600, 5); print(f"{k:6d} {np.mean([s[i:i + 20] in book for i in range(0, len(s) - 20, 5)]):17.0%}    ...{s[300:350]}")
