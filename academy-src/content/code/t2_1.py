# How strong must the evidence be? That depends on the claim. Doubt is a dose, not a wall.
def after(before, ratio): o = before / (1 - before) * ratio; return o / (1 + o)

claims = {"my neighbour has a dog": 0.4, "a new drug works, first study": 0.1, "a stone floats in the air": 1e-6}
print("evidence that fits 20 times better if the claim is true:")
for c, p in claims.items(): print(f"  {c:32s} before {p:8.4%}   after {after(p, 20):8.4%}")

print("\nhow strong must it be, to reach 95%?")
for c, p in claims.items(): print(f"  {c:32s} {0.95 / 0.05 / (p / (1 - p)):16,.0f} times better")
