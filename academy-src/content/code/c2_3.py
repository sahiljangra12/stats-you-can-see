import re, csv, io
# A list with genes, codes and long numbers. We save it, open it as a spreadsheet would by default, and save it again.
rows = [["name", "code", "barcode"], ["SEPT2", "00713", "4006381333931"], ["MARCH1", "1E5", "9007199254740993123"], ["TP53", "3-4", "0012345678905"], ["DEC1", "2E10", "5901234123457"], ["BRCA1", "10/12", "1234567890123456789"]]
MONTH = dict(JAN=1, FEB=2, MAR=3, MARCH=3, APR=4, MAY=5, JUN=6, JUL=7, AUG=8, SEP=9, SEPT=9, OCT=10, NOV=11, DEC=12); SHORT = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()
def helpful(cell):
    """what a program makes of a cell if nobody has told it that this is text"""
    if m := re.fullmatch(r"([A-Z]+)(\d{1,2})", cell):
        if m[1] in MONTH and 1 <= int(m[2]) <= 28: return f"{int(m[2])}-{SHORT[MONTH[m[1]] - 1]}"
    if m := re.fullmatch(r"(\d{1,2})[-/](\d{1,2})", cell):
        if int(m[1]) <= 12: return f"{int(m[2])}-{SHORT[int(m[1]) - 1]}"
    if re.fullmatch(r"\d+(E\d+)?", cell): return cell[:15] + "0" * (len(cell) - 15) if len(cell) > 15 else f"{float(cell):.0f}"          # fifteen digits are kept
    return cell
out = [rows[0]] + [[helpful(c) for c in r] for r in rows[1:]]; bad = 0
for r, q in zip(rows[1:], out[1:]):
    for a, b in zip(r, q):
        if a != b: bad += 1; print(f"{a:>22s}  ->  {b}")
print(f"\n{bad} of {5 * 3} cells have changed. No warning, no message, and the file still looks fine.")
again = list(csv.reader(io.StringIO("\n".join(",".join(r) for r in out)))); print("can one get back what was there?", [helpful(c) for c in again[1]] == rows[1])
safe = [[c for c in r] for r in rows]; print("read as text and only then converted by hand:", safe == rows)
