# Many hands. Some of the work cannot be shared, and the hands have to talk to each other.
def faster(hands, alone, talk=0.): return 1 / (alone + (1 - alone) / hands + talk * (hands - 1))
print("hands      all can be shared    5% cannot    20% cannot    5% cannot, and they talk")
for h in (1, 2, 4, 8, 16, 64, 1024): print(f"{h:5d} {faster(h, 0):21.1f} {faster(h, .05):12.1f} {faster(h, .2):13.1f} {faster(h, .05, .002):19.1f}")
print(f"most for 5%: {1 / .05:.0f} times. Best number of hands if they talk: {max(range(1, 2000), key=lambda h: faster(h, .05, .002))}")
# And two hands in one till: each reads, adds 1, writes back. In between the other one may have been there.
def till(together, times=10000, seed=5):
    u = np.random.default_rng(seed).random(8 * times); money, held, left, i = 0, [None, None], [times, times], 0
    while any(left) or held != [None, None]:
        w = int(u[i % len(u)] < .5); i += 1
        if held[w] is None and left[w] and (together or held[1 - w] is None): held[w] = money; left[w] -= 1       # read
        elif held[w] is not None: money = held[w] + 1; held[w] = None                                            # write
    return money
print(f"\n20,000 coins put in by two hands. In the till: {till(True):,}. If only one at a time may reach in: {till(False):,}")
