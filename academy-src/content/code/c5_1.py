# A museum sells tickets. Two ways to arrange the same program, as pieces of text that really run
by_task = {"price": "def price(t, n):\n    if t == 'adult': return 12 * n\n    if t == 'child': return 5 * n",
           "doors": "def doors(t, n):\n    if t == 'adult': return 1\n    if t == 'child': return 2",
           "label": "def label(t, n):\n    if t == 'adult': return f'{n} x adult'\n    if t == 'child': return f'{n} x child, with an adult'"}
by_kind = {"Adult": "class Adult:\n    price = lambda s, n: 12 * n\n    doors = lambda s, n: 1\n    label = lambda s, n: f'{n} x adult'",
           "Child": "class Child:\n    price = lambda s, n: 5 * n\n    doors = lambda s, n: 2\n    label = lambda s, n: f'{n} x child, with an adult'"}
def start(pieces): box = {}; [exec(p, box) for p in pieces.values()]; return box
f, o = start(by_task), start(by_kind); print("functions:", [f[k]("child", 3) for k in ("price", "doors", "label")]); c = o["Child"](); print("objects:  ", [c.price(3), c.doors(3), c.label(3)], "\n")
# Next year two wishes come. First: a new kind of ticket, for a school class. Second: a new task, how many guides are needed
def wish(pieces, more): new = dict(pieces); [new.__setitem__(k, new.get(k, "") + t) for k, t in more.items()]; start(new); return sum(k in pieces for k in more), sum(k not in pieces for k in more)
school = ({k: t for k, t in (("price", "\n    if t == 'class': return 40"), ("doors", "\n    if t == 'class': return 3"), ("label", "\n    if t == 'class': return 'a class of ' + str(n)"))}, {"School": "class School:\n    price = lambda s, n: 40\n    doors = lambda s, n: 3\n    label = lambda s, n: 'a class of ' + str(n)"})
guides = ({"guides": "def guides(t, n): return {'adult': 0, 'child': 1}[t]"}, {"Adult": "\n    guides = lambda s, n: 0", "Child": "\n    guides = lambda s, n: 1"})
print(f"{'wish':28s}{'arranged by':14s}{'old pieces to open':>20s}{'new pieces':>12s}")
for name, (x, y) in (("a new kind of ticket", school), ("a new task", guides)):
    for how, p, w in (("functions", by_task, x), ("objects", by_kind, y)): a, b = wish(p, w); print(f"{name:28s}{how:14s}{a:20d}{b:12d}")
