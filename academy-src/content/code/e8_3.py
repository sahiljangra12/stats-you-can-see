# A service gets requests. Each one needs 0.1 seconds on average. How long does one wait?
import numpy as np
r = np.random.default_rng(83)
def wait(rate, servers, n=40000):
    """requests come by chance. Each goes to the server that is free first"""
    come = np.cumsum(-np.log(1 - r.random(n)) / rate); work = -np.log(1 - r.random(n)) * .1; free = [0.] * servers; W = np.empty(n)
    for i in range(n): j = min(range(servers), key=free.__getitem__); start = max(come[i], free[j]); W[i] = start - come[i]; free[j] = start + work[i]
    return W.mean() * 1000, np.quantile(W, .95) * 1000
print("how busy    waiting, one server    one in twenty waits longer than    four servers, equally busy")
for b in (.3, .5, .8, .9, .95): a, q = wait(b * 10, 1); c, _ = wait(b * 40, 4); print(f"{b:7.0%} {a:19.0f} ms {q:27.0f} ms {c:25.0f} ms")
# A thermostat for servers. It does not get orders, but a goal: about 60% busy.
load = [20, 20, 25, 60, 120, 120, 118, 60, 30, 20]; have = 4; broken = {5: 6}; print("\nminute    requests a second    servers    busy")
for m, L in enumerate(load): have -= broken.get(m, 0); busy = min(1, L * .1 / have); print(f"{m:6d} {L:17d} {have:13d} {busy:9.0%}{'   six have just failed' if m in broken else ''}"); have = max(2, int(np.ceil(L * .1 / .6 - 1e-9)))
