# 100,000 people. 1 in 1,000 is ill. The test finds every ill person, and is wrong for 5% of the healthy.
people = 100_000
ill = people // 1000
healthy = people - ill
found, false_alarm = ill, healthy * 5 // 100
print("ill and positive    :", found)
print("healthy and positive:", false_alarm)
print(f"ill, if positive    : {found / (found + false_alarm):.1%}")

# The same with Bayes' theorem
def bayes(prior, if_true, if_false):
    return prior * if_true / (prior * if_true + (1 - prior) * if_false)

print(f"by the formula      : {bayes(0.001, 1, 0.05):.1%}")
for prior in (0.0001, 0.001, 0.01, 0.1, 0.5):
    print(f"before {prior:7.2%}   after one positive test {bayes(prior, 1, 0.05):6.1%}")
