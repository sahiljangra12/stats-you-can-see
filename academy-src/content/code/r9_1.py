import numpy as np
# London 1854. Two companies, pipes in the same streets, often in neighbouring houses. Deaths from cholera in seven weeks (John Snow, 1855).
table = {"Southwark and Vauxhall": (40046, 1263), "Lambeth": (26107, 98), "rest of London": (256423, 1422)}
print("water from                 houses    deaths    per 10,000 houses")
for k, (h, d) in table.items(): print(f"{k:24s} {h:8,d} {d:9,d} {10000 * d / h:20.0f}")
(h1, d1), (h2, d2) = list(table.values())[:2]; a, b = d1 / h1, d2 / h2
print(f"\ndirty water: {a / b:.1f} times as many deaths. 95% interval {a / b / np.exp(1.96 * np.sqrt(1 / d1 + 1 / d2)):.1f} to {a / b * np.exp(1.96 * np.sqrt(1 / d1 + 1 / d2)):.1f}")
print(f"with the water of Lambeth, about {d1 - h1 * b:,.0f} of the {d1:,} would not have died")
