import math
import numpy as np

print("0.1 + 0.2        =", 0.1 + 0.2)
print("is that 0.3?      ", 0.1 + 0.2 == 0.3)
print("0.1 in the machine:", format(0.1, ".25f"))
print("close enough?     ", math.isclose(0.1 + 0.2, 0.3))

print("\nthe next number after      is further away by")
for x in (1.0, 1_000.0, 1e9, 1e16):
    print(f"{x:20,.0f}      {np.spacing(x):.3g}")
print("\n1e16 + 1 - 1e16 =", 1e16 + 1 - 1e16)
