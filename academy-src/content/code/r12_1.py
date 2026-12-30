# The same result, told twice. The star marks the verb that says what happened. Who has to carry more in his head?
import re
A = """An improvement in the sleep quality of nurses on rotating shifts, whose schedules change weekly and often without notice, was *observed.
A plan that was announced four weeks before by the ward manager in cooperation with the staff council *was the cause.
Fewer mistakes in the preparation of medicines, an area in which errors are frequent and may have serious consequences, *occurred as well."""
B = """Nurses on rotating shifts *sleep badly, because their plan changes every week.
We *announced the plan four weeks before, together with the nurses.
Then the nurses *slept 40 minutes longer each night.
And after longer nights, they *made fewer mistakes with medicines."""
small = set("a an the of in on and or for to by with as was is are were it we they their this that which whose then after each every before not because".split()); words = lambda s: re.findall(r"[a-z0-9]+", s.lower()); stem = lambda w: w[:5]
def measure(text):
    S = text.split("\n"); before = [len(words(s.split("*")[0])) for s in S]; known = 0
    for a, b in zip(S, S[1:]): old = {stem(w) for w in words(a) if w not in small}; known += any(stem(w) in old for w in words(b)[:6] if w not in small)
    n = [len(words(s)) for s in S]; return sum(n), sum(n) / len(n), max(before), sum(before) / len(before), f"{known} of {len(S) - 1}"
print(f"{'':48s}{'version A':>12s}{'version B':>12s}"); a, b = measure(A), measure(B)
for t, x, y in zip(("words in all", "words in a sentence", "words until the verb comes, at worst", "words until the verb comes, on average", "sentences that begin with something known"), a, b): f = lambda v: f"{v:.1f}" if isinstance(v, float) else str(v); print(f"{t:48s}{f(x):>12s}{f(y):>12s}")
print("\nHow large was the effect?   A:", re.findall(r"\d+ \w+", A) or "not said", "  B:", re.findall(r"\d+ \w+", B))
