# How good are your tests? Build mistakes into the program on purpose, and count how many of them are noticed.
SOURCE = """
def price(age, students, day):
    p = 12
    if age < 6: return 0
    if age < 18 or students: p = 8
    if age >= 65: p = 9
    if day == 'mon': p = p - 2
    return p
"""
CHANGES = [("< 6", "<= 6"), ("< 6", "< 5"), ("< 18", "<= 18"), ("or students", "and students"), ("p = 8", "p = 9"), (">= 65", "> 65"),
           ("p = 9", "p = 8"), ("'mon'", "'tue'"), ("p - 2", "p + 2"), ("p - 2", "p - 1"), ("p = 12", "p = 13"), ("return 0", "return 1")]
def build(text): box = {}; exec(text, box); return box["price"]
right = build(SOURCE)
mutants = [build(SOURCE.replace(a, b, 1)) for a, b in CHANGES]
sets = {"every line runs once":  [(3, False, "tue"), (30, True, "mon"), (70, False, "tue")],
        "and both sides of each rule": [(3, False, "tue"), (30, True, "mon"), (70, False, "tue"), (30, False, "tue"), (12, False, "wed")],
        "and exactly on the borders":  [(5, False, "tue"), (6, False, "tue"), (17, False, "wed"), (18, False, "tue"), (30, True, "mon"), (64, False, "tue"), (65, False, "wed")]}
for name, tests in sets.items():
    alive = [f"{a} -> {b}" for (a, b), f in zip(CHANGES, mutants) if all(f(*t) == right(*t) for t in tests)]
    print(f"{name:28s} {len(tests)} tests catch {len(CHANGES) - len(alive):2d} of {len(CHANGES)}. Alive: {', '.join(alive) or 'none'}")
