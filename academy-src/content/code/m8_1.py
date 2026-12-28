# A stone falls. After t seconds it has fallen 4.9 * t * t metres.
def fallen(t): return 4.9 * t * t

# How fast is it after exactly 2 seconds? Measure over a shorter and shorter piece of time.
for h in (1, 0.1, 0.01, 0.001, 0.0001):
    print(f"from 2 s to {2 + h:<7} s: {(fallen(2 + h) - fallen(2)) / h:.5f} metres per second")

print("\nby the rule 9.8 * t:", 9.8 * 2)
