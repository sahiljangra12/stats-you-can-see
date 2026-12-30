# “It works on my machine.” A program needs plot, plot needs numbers, and all of them go on changing.
SHOP = {"plot": {(1, 0): {"numbers": (1, 0)}, (1, 1): {"numbers": (1, 0)}, (2, 0): {"numbers": (2, 0)}}, "numbers": {(1, 0): {}, (1, 1): {}, (2, 0): {}, (2, 1): {}}}
BORN = {("plot", (1, 0)): 1, ("numbers", (1, 0)): 1, ("numbers", (1, 1)): 5, ("plot", (1, 1)): 6, ("numbers", (2, 0)): 8, ("numbers", (2, 1)): 11, ("plot", (2, 0)): 9}       # month
def mean(version, x): return sum(x) / len(x) if version < (2, 0) else sum(v for v in x if v is not None) / sum(v is not None for v in x) if version < (2, 1) else round(sum(v for v in x if v is not None) / len(x), 2)
def install(month, wish={"plot": None}, lock=None):
    """takes the newest that exists in this month and fits. With a lock file, takes exactly what stands in it"""
    if lock: return dict(lock)
    got = {}; todo = [(n, None) for n in wish]
    while todo: n, low = todo.pop(); ok = [v for v in SHOP[n] if BORN[n, v] <= month and (low is None or v[0] == low[0] and v >= low)]; got[n] = max(ok); todo += list(SHOP[n][got[n]].items())
    return got
def run(env):
    try: return f"{mean(env['numbers'], [4, 8, None, 6]):.2f}"
    except TypeError: return "stops with an error"
show = lambda e: ", ".join(f"{n} {v[0]}.{v[1]}" for n, v in e.items()); first = None
print("The same program, the same data [4, 8, nothing, 6]. Only the day of the installation differs.\n")
for who, month in (("Ada, January", 1), ("Ben, June", 6), ("Cem, September", 9), ("the server, November", 11)): e = install(month); print(f"{who:22s} {show(e):26s} {run(e)}")
lock = install(9); print(f"\nlock file from Cem: {show(lock)}")
for who, month in (("the server, November", 11), ("in two years", 35)): print(f"{who:22s} {show(install(month, lock=lock)):26s} {run(install(month, lock=lock))}")
