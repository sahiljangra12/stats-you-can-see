import numpy as np
# Three small steps, one after the other: a sum, a bend, an error. Forwards one calculates values, backwards the blame.
x, w, b, target = 1.5, 0.8, -0.2, 0.0
z = w * x + b
a = np.tanh(z)
E = (a - target)**2
print(f"forwards:  sum {z:.3f}, bent {a:.3f}, error {E:.3f}")

dE_da = 2 * (a - target)                                         # how does the error react to a?
dE_dz = dE_da * (1 - a**2)                                       # times: how does a react to the sum?
dE_dw, dE_db = dE_dz * x, dE_dz * 1                              # times: how does the sum react to w and to b?
print(f"backwards: {dE_da:.3f} -> {dE_dz:.3f} -> w {dE_dw:.3f}, b {dE_db:.3f}")

def error(w, b): return (np.tanh(w * x + b) - target)**2
h = 1e-6
print(f"check by trying: w {(error(w + h, b) - error(w - h, b)) / (2 * h):.3f}, b {(error(w, b + h) - error(w, b - h)) / (2 * h):.3f}")
for step in range(20):                                           # and now learn: a little against the blame
    z = w * x + b; a = np.tanh(z); g = 2 * (a - target) * (1 - a**2); w -= .1 * g * x; b -= .1 * g
print(f"after 20 steps the error is {error(w, b):.5f}")
