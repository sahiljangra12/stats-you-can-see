# Three ways to treat the unfinished stories. Only one of them is fair.
m = d[d.treatment == "6-MP"]
print("leave them out      :", round(m.weeks[m.ended == 1].mean(), 1), "weeks on average")
print("pretend they ended  :", round(m.weeks.mean(), 1), "weeks on average")
print("count time at risk  :", round(m.weeks.sum() / m.ended.sum(), 1), "weeks for each relapse")
p = d[d.treatment == "placebo"]
print("placebo             :", round(p.weeks.sum() / p.ended.sum(), 1), "weeks for each relapse")
