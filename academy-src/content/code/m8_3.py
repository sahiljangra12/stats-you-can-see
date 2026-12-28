import numpy as np
# 100 metres in 9.58 s, Berlin 2009: seconds at every 10 metres, as published
m = np.arange(0, 101, 10)
s = np.array([0, 1.89, 2.88, 3.78, 4.64, 5.47, 6.29, 7.10, 7.92, 8.75, 9.58])
v = np.diff(m) / np.diff(s)
print("average speed over each 10 m:", v.round(2))
print("whole race:", round(100 / 9.58, 2), " fastest piece:", v.max().round(2), "m/s =", round(v.max() * 3.6, 1), "km/h")

# Times are rounded to a hundredth. How much does that shake the speeds?
r = np.random.default_rng(1)
S = s + r.uniform(-0.005, 0.005, (20000, 11)); S[:, 0] = 0
for a, b in ((60, 70), (60, 80), (50, 100)):
    speed = (b - a) / (S[:, b // 10] - S[:, a // 10])
    print(f"from {a} to {b:3d} m: {np.percentile(speed, 2.5):.2f} to {np.percentile(speed, 97.5):.2f} m/s")
V = np.diff(m) / np.diff(S, axis=1)
print(f"the piece from 60 to 70 m is the fastest in {np.mean(V.argmax(1) == 6):.0%} of the possible races")
