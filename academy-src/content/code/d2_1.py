import re
import pandas as pd
# A small invented table, as such tables arrive: typed by several people, opened by several programs
raw = pd.DataFrame({
    "gene":   ["SEPT2", "2-Sep", "MARCH1", "1-Mar", "TP53", "tp53 ", "DEC1", "BRCA1"],
    "site":   ["Berlin", "berlin", "Berlin ", "BERLIN", "Paris", "Paris", "paris", "Pariss"],
    "level":  ["4.1", "4,3", "5.0", "4.8", "-99", "7.2", "72", "6.9"]})
print(raw.to_string(index=False))

print("\ndifferent sites, as the computer sees them:", raw.site.nunique())
print("as people see them:", raw.site.str.strip().str.lower().nunique(), "and one of them is a typing error")

date = raw.gene.str.fullmatch(r"\d{1,2}-(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)")
print("names that a program has turned into dates:", raw.gene[date].tolist())
number = pd.to_numeric(raw.level.str.replace(",", "."), errors="coerce")
print("mean of the levels, taken as they are:", round(number.mean(), 2))
print("impossible or doubtful:", number[(number < 0) | (number > 20)].tolist())
