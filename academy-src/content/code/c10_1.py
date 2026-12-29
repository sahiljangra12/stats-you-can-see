import numpy as np
# A computer fetches numbers in packets of 8 from the slow store into a small quick one. Count the trips, not the seconds.
class Quick:
    def __init__(s, packets, size=8): s.room, s.size, s.now, s.trips, s.asked = packets, size, {}, 0, 0
    def get(s, place):
        s.asked += 1; p = place // s.size
        if p in s.now: del s.now[p]                                               # it is here: only note that it was used
        else:
            s.trips += 1
            if len(s.now) == s.room: del s.now[next(iter(s.now))]                 # full: the one that was not used for longest has to go
        s.now[p] = 1
n = 256; f = lambda name, way: (lambda q: ([q.get(i) for i in way], print(f"{name:34s} {q.asked:9,d} {q.trips:14,d} {q.trips / q.asked:12.1%}")))(Quick(64))
print("a table of 256 x 256                 numbers    slow trips    of all")
f("row by row", (i * n + j for i in range(n) for j in range(n))); f("column by column", (i * n + j for j in range(n) for i in range(n)))
f("in blocks of 8 x 8, by columns", (i * n + j for J in range(0, n, 8) for I in range(0, n, 8) for j in range(J, J + 8) for i in range(I, I + 8)))
quick, slow = 1, 100
print(f"\nif a slow trip takes {slow} times as long: row by row {(65536 * quick + 8192 * slow) / 1e6:.2f} million steps, column by column {(65536 * quick + 65536 * slow) / 1e6:.2f} million")
