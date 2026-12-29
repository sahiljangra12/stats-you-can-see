# Three ways to look for a solution: blindly, greedily, or with both eyes open.
from heapq import heappush, heappop
spot = {c: (i % 3, i // 3) for i, c in enumerate(GOAL)}
def guess(s): return sum(abs(i % 3 - spot[c][0]) + abs(i // 3 - spot[c][1]) for i, c in enumerate(s) if c != "0")   # each tile must go at least so far
def search(start, been=1, ahead=1):
    """Always continue where 'moves so far' plus 'moves still needed at least' is smallest."""
    heap = [(ahead * guess(start), 0, start)]; best = {start: 0}; done = set()
    while heap:
        _, g, s = heappop(heap)
        if s in done: continue
        done.add(s); g = best[s]
        if s == GOAL: return g, len(done)
        for t in moves(s):
            if g + 1 < best.get(t, 99): best[t] = g + 1; heappush(heap, (been * (g + 1) + ahead * guess(t), -(g + 1), t))
print("start        shortest    blind: looked at    A*: looked at    greedy: moves, looked at")
for s in ("413726580", "035628147", "867254301"):
    b, a, h = search(s, 1, 0), search(s), search(s, 0, 1); print(f"{s} {far[s]:9d} {b[1]:18,d} {a[1]:16,d} {h[0]:16d} {h[1]:9,d}   A* is the shortest: {a[0] == far[s]}")
print("the guess never promises too much:", all(guess(s) <= far[s] for s in far))
