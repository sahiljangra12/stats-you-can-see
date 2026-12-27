# Are there as many fractions as whole numbers? Walk along the diagonals and skip repetitions.
from fractions import Fraction
def fractions():
    seen, s = set(), 2
    while True:
        for top in range(1, s):
            q = Fraction(top, s - top)
            if q not in seen:
                seen.add(q); yield q
        s += 1

walk = fractions()
print("the list begins:", ", ".join(str(next(walk)) for _ in range(12)))
for target in (Fraction(3, 7), Fraction(22, 7)):
    place = next(i for i, q in enumerate(fractions(), 1) if q == target)
    print(f"{target} has the number {place}")

# Cantor: whatever list of endless 0/1 rows somebody gives you, this row is missing
rows = ["0000000", "1111111", "0101010", "1101001", "0010011", "1000001", "0110110"]
missing = "".join("1" if r[i] == "0" else "0" for i, r in enumerate(rows))
print("\nchanged diagonal:", missing, " in the list?", missing in rows)
