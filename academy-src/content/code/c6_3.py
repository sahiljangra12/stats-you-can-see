import pandas as pd

# Add up the prices of 53,940 diamonds in small numbers (32 bit), in three ways
price = pd.read_csv("diamonds.csv").price.to_numpy()
small = price.astype(np.float32)

one_by_one = np.cumsum(small)[-1]
pairs = small.sum()                      # NumPy adds in blocks, then adds the blocks

total, lost = np.float32(0), np.float32(0)
for p in small:                          # Kahan 1965: remember what fell off, and put it back
    y = p - lost
    t = total + y
    lost = (t - total) - y
    total = t

true = int(price.sum())
print(f"true sum        {true:>12,d}")
for name, v in (("one by one", one_by_one), ("in blocks", pairs), ("with memory", total)):
    print(f"{name:14s}  {int(v):>12,d}   off by {int(v) - true:>7,d}")
print("\nstep between neighbours near the sum:", int(np.spacing(np.float32(true))), "dollars")
