# A lake is a folder full of files. Two people work in it at the same time.
def lake(careful):
    files = {"a": 100, "b": 100, "c": 100}; log = [["a", "b", "c"]]                          # the log says which files count
    def commit(read_at, remove, add):
        now = log[-1]
        if careful and any(f not in now for f in remove): return False                       # somebody else has already replaced this file
        log.append([f for f in now if f not in remove] + add); return True
    v = len(log); files["a2"] = 90; files["a3"] = 105                                          # Ada deletes 10 wrong rows from a. Ben, at the same time, adds 5 to it
    ada = commit(v, ["a"], ["a2"]); ben = commit(v, ["a"], ["a3"]); tries = 1
    if not ben: files["a3"] = files["a2"] + 5; ben = commit(len(log), ["a2"], ["a3"]); tries += 1
    return files, log, tries
rows = lambda files, names: sum(files[f] for f in names)
for careful in (False, True): files, log, tries = lake(careful); print(f"{'with a check in the log' if careful else 'without a check':25s} rows at the end: {rows(files, log[-1])}     right would be 295     Ben needed {tries} tr{'ies' if tries > 1 else 'y'}")
print(f"\nall files in the folder, without a log: {sum(files.values())} rows. Old and new ones, side by side\n\nthe log can also go back:")
for i, names in enumerate(log): print(f"   state {i}: {', '.join(names):12s} {rows(files, names)} rows")
# Half-finished work. A job writes ten files, and the power fails.
r = np.random.default_rng(33); seen = {"folder": 0, "log": 0}
for _ in range(1000): done = int(r.random() * 10); seen["folder"] += 0 < done < 10; seen["log"] += 0
print(f"\n1,000 jobs that break off somewhere: half a result is visible in {seen['folder']} cases, with a log in {seen['log']}")
