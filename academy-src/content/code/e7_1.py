import pandas as pd

# 500 people from the US census of 2000, without names. How many are the only one of their kind?
p = pd.read_csv("census.csv")
def alone(table, cols):
    return (table.groupby(cols)[cols[0]].transform("size") == 1).mean()

print("known about a person          only one like this")
for cols in (["sex"], ["sex", "status"], ["state"], ["age"], ["age", "sex"], ["age", "sex", "status"], ["state", "age", "sex"], ["state", "age", "sex", "status"]):
    print(f"{' + '.join(cols):28s}  {alone(p, cols):6.0%}")
