# The other kind of reasoning: facts and rules. Nothing here has been learned, all of it follows.
facts = {"has feathers", "lays eggs", "cannot fly", "swims"}
rules = [({"has feathers"}, "is a bird"), ({"is a bird", "cannot fly", "swims"}, "is a penguin"), ({"is a penguin"}, "lives in the south"), ({"gives milk"}, "is a mammal")]
def conclude(facts, rules):
    known, why, new = set(facts), {}, True
    while new:
        new = False
        for need, then in rules:
            if need <= known and then not in known: known.add(then); why[then] = need; new = True
    return known, why
known, why = conclude(facts, rules)
for w, n in why.items(): print(f"{w}, because it {' and '.join(sorted(n))}")

# And two against each other. Noughts and crosses, thought through to the end.
LINES = [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]; seen = {}
def value(b, turn):
    if (b, turn) in seen: return seen[b, turn]
    v = next((1 if b[i] == "X" else -1 for i, j, k in LINES if b[i] != "." and b[i] == b[j] == b[k]), None)
    if v is None: v = 0 if "." not in b else (max if turn == "X" else min)(value(b[:i] + turn + b[i + 1:], "O" if turn == "X" else "X") for i in range(9) if b[i] == ".")
    seen[b, turn] = v; return v
print(f"\nperfect play on both sides: {['a draw', 'X wins', 'O wins'][value('.' * 9, 'X')]}, after {len(seen):,d} positions")
print("X in a corner, O answers beside it:", ["a draw", "X wins", "O wins"][value("XO.......", "X")])
