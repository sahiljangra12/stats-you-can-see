import numpy as np
import pandas as pd

d = pd.read_csv("polio.csv")
d["per_100000"] = (1e5 * d.paralytic / d.children).round(1)
print(d.to_string(index=False))
