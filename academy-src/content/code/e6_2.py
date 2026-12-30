# People press a button on their phones. Some are in a tunnel, and their message arrives later. How many pressed between 12:00 and 12:01?
r = np.random.default_rng(62); N = 60000; when = 3600 * r.random(N); u, v = r.random(N), r.random(N)
delay = np.where(u < .9, 1 + 2 * v, np.where(u < .99, -20 * np.log(1 - v), -300 * np.log(1 - v))); comes = when + delay
true = np.bincount((when // 60).astype(int), minlength=60)
print(f"counted by the time of arrival: {np.mean(np.abs(np.bincount((comes // 60).astype(int), minlength=60)[:60] - true) / true):.1%} wrong in a usual minute\n")
print("wait after the minute ends    in the result    corrected later    answer comes after")
for wait in (0, 5, 30, 120, 600):
    late = comes > (when // 60 + 1) * 60 + wait; print(f"{wait:22d} s {1 - late.mean():18.2%} {late.mean():17.2%} {60 + wait:17d} s")
