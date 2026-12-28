# One fact after the other: yesterday's answer is today's beginning
p = 0.001
for i in range(1, 4):
    p = bayes(p, 1, 0.05); print(f"after positive test {i}: {p:.1%}")

# The same with odds: each positive test multiplies them by 1 / 0.05 = 20
odds = 0.001 / 0.999
print("odds:", " -> ".join(f"{odds * 20**i:.3g}" for i in range(4)), " and 8.01 to 1 is", f"{8.008 / 9.008:.1%}")

# But only if the tests err independently. Suppose a false alarm comes from something in the blood that stays:
print(f"second test errs again on 80% of its false alarms: {bayes(bayes(0.001, 1, 0.05), 1, 0.8):.1%}")
