# Machines break. A thousand of them, each fails once in three years. And a job needs 20 stages of 6 minutes.
hours = 1000 / (3 * 365 * 24); print(f"in a hall of 1,000 machines one breaks every {1 / hours:.0f} hours")
def finish(plan, fail=.10, stages=20, rounds=4000, seed=53):
    """fail: chance that a stage loses a machine. plan: begin again, save after each stage, or only repeat the lost piece"""
    r = np.random.default_rng(seed); T = np.zeros(rounds)
    for i in range(rounds):
        done = 0; t = 0.
        while done < stages:
            t += 6 + (1.5 if plan == "save" else 0); broken = r.random() < fail
            if not broken: done += 1
            elif plan == "begin again": done = 0
            elif plan == "lost piece": t += 6 * .1 * (done + 1) / 2; done += 1             # its own share of the earlier stages is done again
        T[i] = t
    return np.median(T) / 60, np.quantile(T, .95) / 60
print("\nplan                             usually, hours    in one of 20 cases longer than")
for name, p in (("nothing breaks", None), ("begin again from the start", "begin again"), ("save everything after each stage", "save"), ("repeat only the lost piece", "lost piece")):
    a, b = finish(p, 0 if p is None else .1); print(f"{name:32s} {a:14.1f} {b:26.1f}")
