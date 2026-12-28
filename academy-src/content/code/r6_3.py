# USA, 1970s. A course helps people into work. 185 were drawn into it by lot, 260 were not. 429 others come from a survey.
import pandas as pd
d = pd.read_csv("jobs.csv")
E = d.groupby("group").mean()
print(E[["age", "school", "married", "earned_1974", "earned_1978"]].round(2).to_string())
print(f"\nas the lottery shows:   {E.earned_1978['course'] - E.earned_1978['lot']:+6.0f} dollars in 1978")
print(f"against the survey:      {E.earned_1978['course'] - E.earned_1978['survey']:+6.0f}")

V = ["age", "school", "black", "married", "earned_1974", "earned_1975"]
t, c = d[d.group == "course"], d[d.group == "survey"]
both = pd.concat([t, c])
X = np.column_stack([np.ones(len(both)), both.group == "course", both[V]]).astype(float)
print(f"with a straight formula: {np.linalg.lstsq(X, both.earned_1978, rcond=None)[0][1]:+6.0f}")

sd = d[V].std().to_numpy()                                      # for each of the 185, the three most similar people of the survey
far = (((t[V].to_numpy()[:, None] - c[V].to_numpy()[None]) / sd)**2).sum(2)
twins = np.argsort(far, 1, kind="stable")[:, :3]
print(f"against three twins:     {(t.earned_1978.to_numpy() - c.earned_1978.to_numpy()[twins].mean(1)).mean():+6.0f}")
