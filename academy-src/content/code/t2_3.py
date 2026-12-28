import pandas as pd
# With which digit do numbers begin? Populations of 218 countries and areas, 2022
expected = np.log10(1 + 1 / np.arange(1, 10))
def digits(x):
    d = np.array([int(f"{v:e}"[0]) for v in x if v > 0]); return np.bincount(d, minlength=10)[1:]
def distance(c):
    e = expected * c.sum(); return ((c - e) ** 2 / e).sum()

real = digits(pd.read_csv("countries_2022.csv").population.dropna())
made_up = digits(r.integers(1_000_000, 10_000_000, 218))      # somebody writes "random" numbers of seven digits
print("first digit      ", *[f"{d:5d}" for d in range(1, 10)])
print("law of Newcomb   ", *[f"{v:5.0f}" for v in expected * 218])
print("populations      ", *[f"{v:5d}" for v in real], "  distance", distance(real).round(1))
print("invented         ", *[f"{v:5d}" for v in made_up], "  distance", distance(made_up).round(1))

honest = np.array([distance(r.multinomial(218, expected)) for _ in range(5000)])
print("\n95 of 100 honest tables stay below", np.quantile(honest, .95).round(1))
heights = digits(r.normal(170, 9, 218))
print("honest heights of people in cm:", *heights, "  distance", distance(heights).round(0))
