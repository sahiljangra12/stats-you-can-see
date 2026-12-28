import random
# "Always keep your right hand on the wall." Does it lead to the middle of every maze?
STEP = [(0, 1), (1, 0), (0, -1), (-1, 0)]                       # up, right, down, left

def maze(n, extra, r):
    """All walls stand. Break through until every cell can be reached. Then break `extra` more walls."""
    open_, seen, path = set(), {(0, 0)}, [(0, 0)]
    while path:
        x, y = path[-1]
        ways = [(x + a, y + b) for a, b in STEP if 0 <= x + a < n and 0 <= y + b < n and (x + a, y + b) not in seen]
        if ways: c = r.choice(ways); open_ |= {((x, y), c), (c, (x, y))}; seen.add(c); path.append(c)
        else: path.pop()
    for _ in range(extra):
        x, y = r.randrange(n), r.randrange(n); a, b = r.choice(STEP)
        if 0 <= x + a < n and 0 <= y + b < n: open_ |= {((x, y), (x + a, y + b)), ((x + a, y + b), (x, y))}
    return open_

def right_hand(open_, goal):
    here, d, been = (0, 0), 0, set()
    while here != goal:
        if (here, d) in been: return False                      # same place, same direction: it will go round for ever
        been.add((here, d))
        for turn in (1, 0, 3, 2):                               # right, straight on, left, back
            e = (d + turn) % 4; there = (here[0] + STEP[e][0], here[1] + STEP[e][1])
            if (here, there) in open_: here, d = there, e; break
    return True

r = random.Random(1)
for extra in (0, 5, 20, 60):
    ok = sum(right_hand(maze(11, extra, r), (5, 5)) for _ in range(500))
    print(f"{extra:3d} walls broken as well: the middle is reached in {ok} of 500 mazes")
