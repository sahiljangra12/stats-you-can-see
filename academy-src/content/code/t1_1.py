# A giant, ten times as tall as you, with the same shape and the same bones
for times in (1, 2, 5, 10):
    weight, bone = times**3, times**2            # weight fills a space, strength is a cross-section
    print(f"{times:2d} x as tall: weight x {weight:4d}, bone area x {bone:3d}, load on each piece of bone x {weight / bone:.0f}")

print("\nto stand as easily as you, the giant needs legs", round(10**0.5, 2), "times thicker than those of an enlarged human")
