import pandas as pd

d = pd.read_csv("remission.csv")   # weeks in remission; ended = 1 if the illness came back, 0 if we only know "at least"

def kaplan_meier(weeks, ended):
    """Survival curve: multiply the chances of getting past each week with an event."""
    s, rows = 1.0, []
    for t in sorted(set(weeks[ended == 1])):
        at_risk = (weeks >= t).sum()
        events = ((weeks == t) & (ended == 1)).sum()
        s *= 1 - events / at_risk
        rows.append((t, at_risk, events, round(s, 3)))
    return pd.DataFrame(rows, columns=["week", "at risk", "relapses", "still well"])

for name, g in d.groupby("treatment"):
    print(name, "|", len(g), "patients,", (g.ended == 0).sum(), "unfinished stories")
    print(kaplan_meier(g.weeks, g.ended).to_string(index=False), "\n")
