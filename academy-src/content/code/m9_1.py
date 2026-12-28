import numpy as np
# A landscape: height above the sea for every place (x, y)
def height(p): x, y = p; return x**2 + 3 * y**2 + x * y

def gradient(f, p, h=1e-5):
    """Go a tiny step in each direction, one after the other."""
    p = np.array(p, float); g = np.zeros_like(p)
    for i in range(len(p)):
        e = np.zeros_like(p); e[i] = h
        g[i] = (f(p + e) - f(p - e)) / (2 * h)
    return g

p = np.array([2.0, 1.0])
g = gradient(height, p)
print("height at (2, 1):", height(p), "  gradient:", g.round(4), "  by the rules: 2x + y =", 2 * 2 + 1, " and 6y + x =", 6 * 1 + 2)

print("\none small step of length 0.01 in different directions:")
for deg in range(0, 360, 45):
    d = np.array([np.cos(np.radians(deg)), np.sin(np.radians(deg))])
    print(f"{deg:4d} degrees: {100 * (height(p + 0.01 * d) - height(p)):+6.2f} per unit    gradient . direction = {g @ d:+6.2f}")
print("steepest upward:", round(np.degrees(np.arctan2(g[1], g[0])), 1), "degrees, slope", np.linalg.norm(g).round(2))
