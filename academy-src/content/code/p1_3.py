# Try to break it: use only the years until 1970, then let the model run on without looking.
push = (c.nature + c.human).to_numpy()
early = fit(push, slice(0, 91))
T = run(push, early)
print("feedback found with 1880 to 1970:", round(early, 2))
print(f"warming 2010-19: predicted {T[-10:].mean():.2f} °C, measured {obs[-10:].mean():.2f} °C")
print(f"typical error 1971 to 2019: {np.sqrt(((T - obs)[91:]**2).mean()):.2f} °C")

# The volcano Pinatubo erupted in June 1991. Does the model cool by itself?
yr = c.index.to_numpy()
dip = lambda x: x[(yr == 1992) | (yr == 1993)].mean() - x[(yr == 1990) | (yr == 1991)].mean()
print(f"\n1992-93 against 1990-91: model {dip(T):+.2f} °C, measured {dip(obs):+.2f} °C")

# Take out one cause at a time
l = fit(push)
print(f"\nwarming 2010-19 with everything: {run(push, l)[-10:].mean():.2f} °C. Without")
for k in ("co2", "other_gases", "particles", "sun", "volcanoes"):
    print(f"  {k:12s} {run(push - c[k].to_numpy(), l)[-10:].mean():5.2f} °C")
