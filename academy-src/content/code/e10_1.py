# An app says how many minutes the food will take. In the laboratory it is good. Then it meets real orders.
import numpy as np, pandas as pd
r = np.random.default_rng(101); N = 12000; bell = lambda n: np.sqrt(-2 * np.log(1 - r.random(n))) * np.cos(2 * np.pi * r.random(n))
km = .5 + 6 * r.random(N); hour = (11 + 12 * r.random(N)).astype(int); rain = r.random(N) < .25; crowd = np.isin(hour, (12, 13, 19, 20)); early = (r.random(N) * 20 + 25 * crowd).astype(int); late = (r.random(N) * 20 + 25 * crowd).astype(int)
minutes = 8 + 4 * km + 6 * rain + .25 * early + .25 * late + 2.5 * bell(N)                  # orders of the same hour: those before mine, and those after mine
def kitchen_lab(): return pd.DataFrame(dict(km=km, rain=rain * 1., crowd=crowd * 1., orders=early + late))                             # calculated the next morning, from finished tables
def kitchen_live(miles=True, clock=True, future=True):                                                # calculated at the counter, by another team, in another language
    h = hour - 1 if clock else hour; return pd.DataFrame(dict(km=km / 1.609 if miles else km, rain=rain * 1., crowd=np.isin(h, (12, 13, 19, 20)) * 1., orders=early if future else early + late))
learn = np.arange(N) < 8000; test = ~learn; fit = lambda D: np.linalg.lstsq(np.column_stack([np.ones(learn.sum()), D[learn]]), minutes[learn], rcond=None)[0]; say = lambda b, D: np.column_stack([np.ones(test.sum()), D[test]]) @ b
off = lambda b, D: abs(say(b, D) - minutes[test]).mean(); b = fit(kitchen_lab()); print(f"in the laboratory: {off(b, kitchen_lab()):.1f} minutes off on average\nat the counter:    {off(b, kitchen_live()):.1f} minutes off\n")
for name, a in (("miles put right", dict(miles=False)), ("clock put right", dict(clock=False)), ("both put right", dict(miles=False, clock=False))): print(f"{name:42s}{off(b, kitchen_live(**a)):5.1f}")
honest = kitchen_live(False, False, True); print(f"{'and learned only with what one knows then':42s}{off(fit(honest), honest):5.1f}")
L, C = kitchen_lab()[:200], kitchen_live()[:200]; print("\nthe same 200 orders through both kitchens, share of equal numbers:\n  ", "   ".join(f"{c} {np.isclose(L[c], C[c]).mean():.0%}" for c in L))
