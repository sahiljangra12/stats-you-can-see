# A forecast is not yet a decision. A loaf costs 1 to bake and sells for 4. What is left over is thrown away.
cost, price = 1.0, 4.0
def earned(bake, asked): return (price * np.minimum(bake, asked) - cost * bake).mean()

spread = (asked[old] - model[old]).std()
print("spread around the model:", spread.round(1), "loaves")
print("\nbake more than the forecast by   earned per day   days sold out")
for extra in (-10, 0, 5, 8, 12, 20, 30):
    bake = model[new] + extra
    print(f"{extra:15d} {earned(bake, asked[new]):24.1f} {np.mean(asked[new] > bake):14.0%}")
print("\nrule: be sold out on", f"{cost / price:.0%}", "of the days, so bake", round(0.6745 * spread, 1), "more")
