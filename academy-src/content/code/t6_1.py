import re, pandas as pd
b = pd.read_csv("bcg.csv")
def say(bad, treated, bad0, control, what):
    p, q = bad / treated, bad0 / control; print(f"{what}\n   {1 - p / q:.0%} fewer cases\n   {100 * (q - p):.2f} points fewer\n   {1000 * p:.1f} instead of {1000 * q:.1f} of a thousand people fall ill\n   {1 / (q - p):.0f} people have to be treated so that one is spared\n")
m = b.loc[b.trial.str.contains("Hart")].iloc[0]; say(m.ill_vaccine, m.ill_vaccine + m.well_vaccine, m.ill_without, m.ill_without + m.well_without, f"BCG vaccine against tuberculosis, {m.trial}, {m.year}, Great Britain. Four true sentences:")
say(2, 10000, 4, 10000, "an invented remedy, the same four sentences:")
A = "Utilising a stratified randomised allocation methodology, a statistically significant attenuation of tuberculosis incidence was demonstrated in the intervention cohort relative to the comparator population."
B = "We drew lots. Half of the people got the vaccine. After some years we counted who had fallen ill. With the vaccine there were fewer."
def hard(t): w = re.findall(r"[A-Za-z]+", t); s = len(re.findall(r"[.!?]", t)); return len(w) / s, sum(len(x) > 9 for x in w) / len(w)
for name, t in (("version A", A), ("version B", B)): u, v = hard(t); print(f"{name}: {u:4.1f} words in a sentence, {v:.0%} long words")
