# Look inside. Which of the 48 cells does it need for the eight?
H, P = run(X[te]); y = t[te]; hit = lambda off, k: (run(X[te], off)[1].argmax(1) == y)[y == k].mean()
like = np.array([np.corrcoef(H[:, j], y == 8)[0, 1] if H[:, j].std() > 0 else 0 for j in range(48)]); order = np.argsort(-like)
print("the cells that light up for an 8:", *[f"no. {j} ({like[j]:.2f})" for j in order[:3]])
print("\nswitched off              eights right    all others right")
others = lambda off: (run(X[te], off)[1].argmax(1) == y)[y != 8].mean()
for name, off in (("nothing", []), ("the first one", order[:1]), ("the first three", order[:3]), ("the first ten", order[:10]), ("ten that care least", np.argsort(abs(like))[:10])): print(f"{name:24s} {hit(off, 8):13.0%} {others(off):18.0%}")
# And turn it round: add what an eight does to the cells, and see what the network says about threes.
push = H[y == 8].mean(0) - H[y == 3].mean(0); h3 = H[y == 3]
print("\npush towards 8    threes that are now called an 8")
for z in (0, .5, 1, 1.5): print(f"{z:14} {(soft((h3 + z * push) @ w[2] + w[3]).argmax(1) == 8).mean():26.0%}")
