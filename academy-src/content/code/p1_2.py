# Which world looks like ours? Fit the one unknown number, the feedback, with nature alone and with everything.
obs = c.temperature.to_numpy()
SEA = 8                                       # the warmed layer of the sea: 8 watt-years for each square metre and degree

def run(push, feedback):
    T = world(push - push[:30].mean(), feedback, SEA)
    return T - T[:30].mean()

def fit(push, years=slice(None)):
    miss = lambda l: ((run(push, l) - obs)[years]**2).mean()
    return min(np.arange(.3, 4.01, .05), key=miss)

print("world          feedback   typical error   warming 2010-19   measured")
for name, push in (("nature alone", c.nature), ("people alone", c.human), ("both", c.human + c.nature)):
    l = fit(push.to_numpy()); T = run(push.to_numpy(), l)
    print(f"{name:13s}  {l:8.2f}   {np.sqrt(((T - obs)**2).mean()):10.2f} °C   {T[-10:].mean():10.2f} °C   {obs[-10:].mean():.2f} °C")
