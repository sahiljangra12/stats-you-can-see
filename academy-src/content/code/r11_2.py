# Something that nobody has measured could be behind it. How strong would it have to be?
def needed(rr): rr = max(rr, 1 / rr); return rr + np.sqrt(rr * (rr - 1))         # VanderWeele and Ding, 2017
print("the risk is so many times larger    the hidden cause would need")
for name, rr in (("dirty water, London 1854", 8.4), ("a weak finding", 1.3), ("its lower limit", 1.05), ("no effect", 1.)): print(f"{name:26s} {rr:7.2f} {needed(rr):24.2f}")
# Check it. A hidden trait is more frequent in the group, and makes people ill. The group itself does nothing.
def seen(more, ill, share): return (1 + share * (ill - 1)) / (1 + share / more * (ill - 1))        # share: how many in the group have the trait
print("\nhow large does nothing look, at most?     the trait makes illness ... times as frequent")
print("in the group ... times as often" + "".join(f"{q:8d}" for q in (2, 4, 8, 16)))
for g in (2, 4, 8, 16): print(f"{g:31d}" + "".join(f"{max(seen(g, i, s / 1000) for s in range(1, 1001)):8.2f}" for i in (2, 4, 8, 16)))
