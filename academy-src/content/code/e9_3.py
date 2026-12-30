# 40,000 requests to a shop. The mean looks good. And yet people write angry letters.
import numpy as np, pandas as pd
r = np.random.default_rng(93); N = 40000; pick = lambda *a: np.array(a)[(r.random(N) * len(a)).astype(int)]
d = pd.DataFrame(dict(place=pick("Delhi", "Lagos", "Lima", "Oslo"), version=pick("v8", "v8", "v8", "v9"), device=pick("phone", "laptop"), server=pick(*[f"s{i}" for i in range(1, 9)])))
ms = {k: m * -np.log(1 - r.random(N)) + m for k, m in (("counter", 10), ("search", 25), ("prices", 15), ("stock", 10))}; ill = (d.server == "s6") & (d.version == "v9"); ms["prices"] = ms["prices"] + np.where(ill, 1500, 0); d["ms"] = sum(ms.values())      # one version on one server
q = lambda x: f"mean {x.mean():5.0f} ms   middle {x.median():5.0f} ms   one in a hundred waits longer than {x.quantile(.99):5.0f} ms"
print("all requests:", q(d.ms)); print(f"slower than one second: {(d.ms > 1000).mean():.1%} of the requests. Of people with 20 requests a day, {1 - (1 - (d.ms > 1000).mean()) ** 20:.0%} meet one\n")
d["slow"] = d.ms > 1000; print("share of slow ones, one question at a time:"); [print(f"   {c:8s}", "  ".join(f"{k} {v:.1%}" for k, v in d.groupby(c).slow.mean().items())) for c in ("place", "device", "version", "server")]
t = d.groupby(["server", "version"]).slow.mean().sort_values(); print(f"\ntwo questions at once: {' with '.join(t.index[-1])} {t.iloc[-1]:.0%}, all others {t.iloc[:-1].max():.0%}")
i = int(np.flatnonzero(ill)[0]); print("the trace of one of them, in ms: ", "  ".join(f"{k} {v[i]:.0f}" for k, v in ms.items()))
print("\npromised    may be out of order in 30 days"); [print(f"{p:8.2%} {(1 - p) * 30 * 24 * 60:12.0f} minutes") for p in (.99, .999, .9999)]
