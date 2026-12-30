# Four reports use the same list of prices, in pounds. Each one is right on its own. Does the order matter?
from itertools import permutations
P = [12., 3., 40., 7., 25.]
def euros(L): [L.__setitem__(i, v * 1.2) for i, v in enumerate(L)]; return round(sum(L) / len(L), 2)      # writes into the list
def spread(L): L.sort(); L.pop(); L.pop(0); return round(L[-1] - L[0], 2)                              # sorts, throws away the largest and the smallest one
def over10(L): return sum(v > 10 for v in L)
def first(L): return round(L[0], 2)
jobs = dict(euros=euros, spread=spread, over10=over10, first=first)
right = tuple(f(list(P)) for f in jobs.values())
def pure(f): return lambda L: f(list(L))                                                               # works on its own copy, and leaves no trace
for name, wrap in (("all write into the same list", lambda f: f), ("each one gets a copy", pure)):
    out = {}
    for order in permutations(jobs): L = list(P); res = {k: wrap(jobs[k])(L) for k in order}; key = tuple(res[k] for k in jobs); out.setdefault(key, []).append(order)
    print(f"{name}: 24 orders give {len(out)} different result{'s' if len(out) > 1 else ''}. All four reports right: in {len(out.get(right, []))} orders")
    for key, w in sorted(out.items(), key=lambda q: -len(q[1]))[:3]: print("     ", dict(zip(jobs, key)), f"  in {len(w)} orders")
class Account:                                                                                         # an object may remember something. But it guards it itself
    def __init__(s): s._have = 0
    def pay_in(s, x): assert x > 0; s._have += x
    def take(s, x): assert 0 < x <= s._have, "not enough"; s._have -= x
import random; random.seed(52); a, open_drawer, refused, low = Account(), 0, 0, 0
for _ in range(10000):
    x, giving = random.randint(1, 100), random.random() < .5; open_drawer += x if giving else -x; low = min(low, open_drawer)
    try: a.pay_in(x) if giving else a.take(x)
    except AssertionError: refused += 1
print(f"\n10,000 movements. Open drawer: at worst {low:,}.   Account: never below 0, {refused} times it said no")
