# How the data lie decides how fast one finds them. The same 20,000 numbers, in three ways.
r = np.random.default_rng(3)
numbers = [int(v * 1e9) for v in r.random(20000)]; wanted = numbers[::200] + [-1 - i for i in range(100)]
look = lambda a, x: next((i + 1 for i, v in enumerate(a) if v == x), len(a))
print(f"a heap on the table:  {np.mean([look(numbers, x) for x in wanted]):9,.1f} looks for one number")
s = sorted(numbers); print(f"sorted, halving:      {np.mean([halving(s, x) for x in wanted]):9,.1f}")
drawers = [[] for _ in range(20000)]                             # a hash table: the number itself says in which drawer it lies
for x in numbers: drawers[x * 2654435761 % 2**32 % 20000].append(x)
print(f"calculated drawer:    {np.mean([look(drawers[x * 2654435761 % 2**32 % 20000], x) if drawers[x * 2654435761 % 2**32 % 20000] else 1 for x in wanted]):9,.1f}   the fullest drawer holds {max(map(len, drawers))}")

def merge_sort(a):
    """Sort both halves, then put them together. Counts the comparisons."""
    if len(a) < 2: return a, 0
    (x, c), (y, d) = merge_sort(a[:len(a) // 2]), merge_sort(a[len(a) // 2:]); out, i, j, n = [], 0, 0, c + d
    while i < len(x) and j < len(y):
        n += 1
        if x[i] <= y[j]: out.append(x[i]); i += 1
        else: out.append(y[j]); j += 1
    return out + x[i:] + y[j:], n
got, n = merge_sort(numbers); print(f"\nsorting 20,000 numbers: {n:,d} comparisons. All with all would be {20000 * 19999 // 2:,d}. Right? {got == s}")
