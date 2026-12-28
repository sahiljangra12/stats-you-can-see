# A robot that knows three words: F = one step forward, L = turn left, R = turn right
def run(program, x=0, y=0, dx=0, dy=1):
    for word in program:
        if   word == "F": x, y = x + dx, y + dy
        elif word == "L": dx, dy = -dy, dx
        elif word == "R": dx, dy = dy, -dx
        else: return f"does not know the word {word!r}"
    return x, y

print("FFRF         ends at", run("FFRF"))
print("FRFRFRFR     ends at", run("FRFRFRFR"), "(a square, back at the start)")
print("FFRf         ", run("FFRf"))

# The same square, said once instead of four times
print("'FR' * 4     ends at", run("FR" * 4))
