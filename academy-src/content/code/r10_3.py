# How surprising is the number? Pretend for each state in turn that it had changed its form.
w = 100 * d.pivot(index="state", columns="quarter", values="signed_up")
change = w[[4, 5, 6]].mean(axis=1) - w[[1, 2, 3]].mean(axis=1)
effect = pd.Series({s: change[s] - change.drop(s).mean() for s in w.index}).sort_values()

print("the five lowest and the three highest of 27")
print(effect.iloc[[0, 1, 2, 3, 4, -3, -2, -1]].round(2).to_string())
rank = list(effect.index).index("California") + 1
far = (effect.abs() >= abs(effect["California"])).sum()
print(f"\nCalifornia is number {rank} from below")
print(f"as far from zero as California, or further: {far} of 27 states")
print("without Michigan the effect is", round(change["California"] - change.drop(["California", "Michigan"]).mean(), 2))
