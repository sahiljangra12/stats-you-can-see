# A server can do 120 requests a second, 90 come. For ten seconds it stands still. What happens afterwards?
import numpy as np
from collections import deque
def storm(again, wait, chance=False, limit=10**9, seed=92, T=220, able=120, load=90, down=(30, 40), patience=2):
    """whoever has no answer after two seconds sends the request once more, up to `again` times. The server does not know that he has given up"""
    r = np.random.default_rng(seed); Q = deque(); later = {}; good = np.zeros(T, int); came = np.zeros(T, int)
    for t in range(T):
        new = [0] * load + later.pop(t, []); came[t] = len(new)
        for k in new:
            if len(Q) < limit: Q.append((t, k))
            elif k < again: w = wait(k); later.setdefault(t + 1 + int(w * (.5 + r.random()) if chance else w), []).append(k + 1)         # told at once: not now
        for _ in range(0 if down[0] <= t < down[1] else able):
            if not Q: break
            a, k = Q.popleft(); good[t] += t - a < patience                         # an answer for somebody who no longer waits is work for nothing
        for a, k in [q for q in Q if q[0] == t - patience + 1 and q[1] < again]: w = wait(k); later.setdefault(t + 1 + int(w * (.5 + r.random()) if chance else w), []).append(k + 1)
    ok = [t for t in range(down[1], T) if good[t:t + 10].mean() >= .98 * load]; return came, good, (ok[0] - down[1] if ok else None)
double = lambda k: 2 ** k; at_once = lambda k: 0
print(f"{'after ten seconds of standstill':48s}{'most in a second':>17s}{'later answered in time':>24s}{'well again after':>18s}")
for name, a in (("nobody asks again", dict(again=0, wait=at_once)), ("all ask again at once, up to 5 times", dict(again=5, wait=at_once)), ("they wait 1, 2, 4, 8, 16 seconds in between", dict(again=5, wait=double, chance=True)), ("the server says no if 200 are waiting", dict(again=5, wait=at_once, limit=200)), ("both together", dict(again=5, wait=double, chance=True, limit=200))):
    c, g, t = storm(**a); print(f"{name:48s}{c.max():17d}{min(1, g[120:].sum() / (90 * 100)):24.0%}{'never' if t is None else str(t) + ' s':>18s}")
print("\nthe second row again, but the standstill is shorter:")
for n in (1, 2, 3, 4, 5): t = storm(5, at_once, down=(30, 30 + n))[2]; print(f"   {n} s: {'never well again' if t is None else f'well again after {t} s'}")
