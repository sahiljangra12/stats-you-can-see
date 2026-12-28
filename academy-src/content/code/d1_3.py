# Which project helps the bakery more: a better model, or a better question?
t = asked[new]
plain, clever = same_day, model[new]
extra = lambda guess: np.quantile(asked[old][7:] - asked[old][:-7], .75) if guess is plain else np.quantile(asked[old] - model[old], .75)
print("                                        loaves off   earned per day")
for name, guess, more in (("a week ago, baked as it is", plain, 0), ("a week ago, with the right surplus", plain, extra(plain)),
                          ("the model, baked as it is", clever, 0), ("the model, with the right surplus", clever, extra(clever)), ("knowing the future", t, 0)):
    print(f"{name:40s} {np.abs(t - guess).mean():8.1f} {earned(guess + more, t):15.1f}")

# And if the forecast comes at 6 o'clock, but the dough is made at 4?
late = np.full(t.size, asked[old].mean())
print(f"\nthe best model, two hours too late: {earned(late, t):.1f}   (they bake the old mean)")
# And if the world changes, and nobody looks?
moved = t * 0.7
print(f"a new shop next door takes 30%, nobody notices: {earned(clever + extra(clever), moved):.1f}   noticed after a week: {np.r_[earned(clever[:7] + extra(clever), moved[:7]) * 7, earned(clever[7:] * .7 + extra(clever) * .7, moved[7:]) * (t.size - 7)].sum() / t.size:.1f}")
