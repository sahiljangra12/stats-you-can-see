import numpy as np, pandas as pd

# Share of people who sign up as organ donors when they renew their driving licence. 27 US states, six quarters.
d = pd.read_csv("donors.csv")
d["changed"] = d.state == "California"      # changed its form in July 2011
d["after"] = d.quarter >= 4                 # quarters 4, 5, 6 come after the change

m = 100 * d.groupby(["changed", "after"]).signed_up.mean().unstack()
m.index, m.columns = ["26 other states", "California"], ["before", "after"]
m["difference"] = m.after - m.before
print(m.round(2).to_string())
did = m.difference["California"] - m.difference["26 other states"]
print(f"\ndifference in differences: {did:.2f} points")
