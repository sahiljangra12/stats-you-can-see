# Nine steps, every night from 1:10. At 6:00 the report has to be there. Step 4 breaks.
from graphlib import TopologicalSorter
steps = {"1 fetch sales": (40, []), "2 fetch weather": (15, []), "3 fetch stock": (25, []), "4 clean sales": (35, [1]), "5 clean stock": (20, [3]), "6 join": (30, [4, 5, 2]), "7 totals": (20, [6]), "8 forecast": (45, [6]), "9 report": (5, [7, 8])}
T = {int(k[0]): (k[2:], m, need) for k, (m, need) in steps.items()}; clock = lambda m: f"{m // 60}:{m % 60:02d}"
def night(start, done=(), hands=1, fails=None):
    """gives each step its time. A step begins when all it needs is finished, and a hand is free"""
    end = {k: start for k in done}; free = [start] * hands; plan = {}; order = [k for k in TopologicalSorter({k: v[2] for k, v in T.items()}).static_order() if k not in done]; order.sort()
    for k in order: h = free.index(min(free)); a = max([free[h]] + [end[n] for n in T[k][2]]); end[k] = free[h] = a + T[k][1]; plan[k] = (a, end[k])
    return plan
P = night(70); [print(f"   {k} {T[k][0]:14s}{clock(a)} - {clock(b)}   needs {T[k][2] or 'nothing'}") for k, (a, b) in P.items()]
print(f"\nall goes well, one hand: ready at {clock(P[9][1])}     two hands: {clock(night(70, hands=2)[9][1])}     nobody can be quicker than {clock(70 + 40 + 35 + 30 + 45 + 5)}, that is the longest chain")
broke = P[4][0] + 30; print(f"\nstep 4 breaks at {clock(broke)}. Finished until then: 1, 2 and 3. Everything after it is waiting: {[k for k in T if k in (6, 7, 8, 9)]}")
for name, t, done in (("nobody notices it before 8:00, then all from the beginning", 480, ()), ("noticed at once, all from the beginning", broke, ()), ("noticed at once, only what is missing", broke, (1, 2, 3))): e = night(t, done)[9][1]; print(f"   {name:60s} ready at {clock(e):>5s}   {'in time' if e <= 360 else 'too late'}")
