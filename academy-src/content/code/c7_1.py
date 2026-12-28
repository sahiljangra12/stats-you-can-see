import numpy as np
# Two numbers, 50 and 54. How large is the difference that the eye gets to see?
a, b = 50, 54
def bar(v, start, scale): return "#" * int(round((v - start) * scale))
print(f"in the data: {b / a - 1:.0%} more\n")
print("axis begins at   second bar longer by   lie factor")
for start in (0, 25, 40, 48):
    seen = (b - start) / (a - start) - 1
    print(f"{start:14d} {seen:21.0%} {seen / (b / a - 1):12.1f}")
for start in (0, 48):
    s = 40 / (b - start)
    print(f"\nfrom {start}:\n  2025 {bar(a, start, s)}\n  2026 {bar(b, start, s)}")

# Circles: the eye sees the area. Whoever makes the width follow the number, squares it
print(f"\ntwice the number, circle twice as wide: area {2**2} times as large, lie factor {(2**2 - 1) / (2 - 1):.0f}")
print(f"honest: {np.sqrt(2):.2f} times as wide")
