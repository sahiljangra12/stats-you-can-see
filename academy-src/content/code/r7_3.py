# How strong would a hidden common cause U have to be to explain the whole difference?
# U is yes or no. p1 and p0: how common it is among smokers and others. g: grams it takes away.
b1 = -fit(b.weight_kg.to_numpy() * 1000, b.smokes)[0]
print(f"difference to explain: {b1:.0f} g")
print("grams U must take away, for each gap in how common it is:")
for gap in (0.1, 0.2, 0.3, 0.5):
    print(f"  {gap:.0%} more common among smokers: {b1/gap:6.0f} g")
