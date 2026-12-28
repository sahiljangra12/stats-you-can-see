from math import sin, cos, exp
# Speed from distance, and distance back from speed
def slope(f, x, h=1e-5): return (f(x + h) - f(x - h)) / (2 * h)

for name, f, rule in (("x^3", lambda x: x**3, lambda x: 3 * x**2), ("sin x", sin, cos), ("e^x", exp, exp)):
    print(f"{name:6s} at x = 2: measured {slope(f, 2):.6f}   rule {rule(2):.6f}")

def add_up(f, a, b, n):
    """Many thin strips, each as high as f in its middle."""
    w = (b - a) / n
    return sum(f(a + (i + 0.5) * w) for i in range(n)) * w

print("\nspeed 9.8 t, added up from 0 to 3 s:", round(add_up(lambda t: 9.8 * t, 0, 3, 1000), 6), " fallen(3) =", round(fallen(3), 6))

print("\nToo small a step is also wrong:")
for h in (1e-2, 1e-6, 1e-10, 1e-14): print(f"h = {h:.0e}: {(fallen(2 + h) - fallen(2)) / h:.6f}")
