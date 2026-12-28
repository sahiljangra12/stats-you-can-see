# An API is a counter: you ask in a fixed form, and you get an answer in a fixed form. This one is a play server.
STORE = [dict(day=i, impulse=round(1 + (i * 7 % 5) / 10, 1), unit="lbf s" if i > 8 else "N s") for i in range(1, 13)]
calls = 0
def server(page):
    global calls; calls += 1
    if calls % 3 == 0: return 503, {}                           # busy. Every third question gets no answer
    part = STORE[(page - 1) * 5: page * 5]
    return 200, dict(items=part, next=page + 1 if page * 5 < len(STORE) else None)

def careless():
    status, answer = server(1); return sum(x["impulse"] for x in answer["items"])
def careful():
    total, page = 0, 1
    while page:
        for attempt in range(5):
            status, answer = server(page)
            if status == 200: break
        else: raise RuntimeError("no answer after five attempts")
        for x in answer["items"]:
            if x["unit"] not in ("N s", "lbf s"): raise ValueError(f"unknown unit {x['unit']}")
            total += x["impulse"] * (4.448 if x["unit"] == "lbf s" else 1)
        page = answer["next"]
    return total
print(f"careless: {careless():6.2f}   only the first page, and no look at the units")
print(f"careful:  {careful():6.2f}   newton seconds, from all {len(STORE)} days, with {calls - 1} questions")
print(f"the last four days, read as newton seconds: {sum(x['impulse'] for x in STORE[8:]):.1f} instead of {4.448 * sum(x['impulse'] for x in STORE[8:]):.1f}")
