# The eclipse of 1919: by how much does the Sun bend the light of the stars behind it? Arcseconds at its edge.
theories = {"no bending": 0.0, "half (Newton)": 0.87, "full (Einstein)": 1.75}
photographs = {"Sobral, 4-inch": (1.98, 0.18), "Principe": (1.61, 0.45)}   # value, standard error

def log_fit(value, se, prediction):
    return -0.5 * ((value - prediction) / se)**2

print("distance from the prediction, in standard errors")
for name, (v, s) in photographs.items():
    print(f"  {name:15s}", {t: round((v - p) / s, 1) for t, p in theories.items()})

both = {t: sum(log_fit(v, s, p) for v, s in photographs.values()) for t, p in theories.items()}
print("\nhow many times better than Newton does Einstein fit?", f"{np.exp(both['full (Einstein)'] - both['half (Newton)']):,.0f}")
one = log_fit(*photographs["Principe"], 1.75) - log_fit(*photographs["Principe"], 0.87)
print("with Principe alone:", round(np.exp(one), 1))
# The third instrument was out of focus. Its two possible readings were 0.93 and 1.52.
for v in (0.93, 1.52):
    r = log_fit(v, 0.45, 1.75) - log_fit(v, 0.45, 0.87)
    print(f"third instrument, read as {v}: factor {np.exp(r):.2f}")
