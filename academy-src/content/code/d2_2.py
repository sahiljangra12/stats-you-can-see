# Repair without inventing: never touch the original, write down every change, leave open what one cannot know
clean, log = raw.copy(), []
def change(row, col, new, why):
    log.append((row, col, clean.loc[row, col], new, why)); clean.loc[row, col] = new

for i in raw.index:
    g = clean.gene[i].strip().upper()
    if g != clean.gene[i] and not date[i]: change(i, "gene", g, "spaces and capitals")
    if date[i]: change(i, "gene", None, "a date. Was it " + {"Sep": "SEPT2", "Mar": "MARCH1, or MARC1"}[g[2:].title()] + "? Ask")
    s = {"pariss": "Paris"}.get(clean.site[i].strip().lower(), clean.site[i].strip().title())
    if s != clean.site[i]: change(i, "site", s, "one spelling for one place")
clean["level"] = pd.to_numeric(clean.level.str.replace(",", ".")).astype(float)
change(4, "level", float("nan"), "-99 was the code for: not measured")

for l in log: print(f"row {l[0]}  {l[1]:5s}  {str(l[2]):8s} -> {str(l[3]):6s}  {l[4]}")
print("\n", clean.to_string(index=False))
print("\nchanges:", len(log), " still open: genes", int(clean.gene.isna().sum()), " levels", int(clean.level.isna().sum()))
print("72 stays, with a question mark. It may be 7.2, and it may be the news.  mean without it:", round(clean.level.drop(6).mean(), 2))
