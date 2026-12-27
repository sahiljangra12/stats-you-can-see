import numpy as np, pandas as pd

# Temperature of the Earth against the mean of 1880 to 1909, and everything that pushes it, in watts per square metre
c = pd.read_csv("climate.csv", index_col="year")
c["nature"] = c.volcanoes + c.sun
ten = c.loc[2010:2019].mean() - c.loc[1880:1889].mean()
print("change from 1880-89 to 2010-19")
print(ten[["temperature", "co2", "other_gases", "particles", "sun", "volcanoes", "human", "nature"]].round(2).to_string())

def world(push, feedback, sea):
    """The sea warms until the Earth sends out as much as it receives. One step is one year."""
    T, out = 0.0, []
    for f in push:
        T += (f - feedback * T) / sea
        out.append(T)
    return np.array(out)

print("\na push of 1 watt for ever, feedback 1.3, sea 8:", world([1] * 100, 1.3, 8)[[0, 9, 49, 99]].round(2))
