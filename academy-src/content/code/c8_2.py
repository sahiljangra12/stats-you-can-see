# Small tools that each do one thing, joined by a pipe. In a shell this line would read:
#   cat log.txt | grep error | cut -d' ' -f3 | sort | uniq -c | sort -rn | head -3
import itertools, re
log = """08:01 ok disk
08:02 error network
08:02 error disk
08:03 ok network
08:04 error network
08:07 error login
08:09 error network
08:11 error disk
08:15 ok login""".splitlines()
grep = lambda word: lambda lines: (l for l in lines if re.search(word, l))
cut  = lambda field: lambda lines: (l.split(" ")[field - 1] for l in lines)
sort = lambda lines: iter(sorted(lines))
uniq = lambda lines: (f"{len(list(g)):4d} {k}" for k, g in itertools.groupby(lines))
down = lambda lines: iter(sorted(lines, reverse=True))
head = lambda n: lambda lines: itertools.islice(lines, n)
def pipe(x, *tools):
    for t in tools: x = t(x)
    return list(x)
print("\n".join(pipe(log, grep("error"), cut(3), sort, uniq, down, head(3))))
print("\nwithout the first sort, equal lines are not neighbours:")
print("\n".join(pipe(log, grep("error"), cut(3), uniq, down, head(3))))
