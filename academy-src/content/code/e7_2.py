# Make the answers coarser until everybody hides in a crowd. What is left?
q = p.assign(decade=p.age // 10 * 10, half=(p.age >= 40).map({True: "40 or older", False: "under 40"}))
north = {"Massachusetts", "New York", "Pennsylvania", "New Jersey", "Connecticut", "Maine", "Vermont", "New Hampshire", "Rhode Island"}
q["region"] = q.state.isin(north).map({True: "Northeast", False: "elsewhere"})

print("published                      only one like this   smallest crowd")
for cols in (["state", "age", "sex"], ["state", "decade", "sex"], ["region", "decade", "sex"], ["region", "half", "sex"], ["half", "sex"]):
    print(f"{' + '.join(cols):28s}  {alone(q, cols):14.1%}   {q.groupby(cols).size().min():12d}")

# A crowd is not enough: what do all members of a small crowd have in common?
g = q[q.decade == 0].groupby(["region", "sex"]).status.nunique()
print("\nchildren under 10: different kinds of marital status in each crowd:", sorted(g.unique().tolist()))
