import numpy as np
# Coffee at 90 degrees in a room of 20. The rule: each minute it loses 5% of what it is warmer than the room.
def cool(step, minutes=30, warm=90., room=20., k=.05):
    for _ in range(round(minutes / step)):
        warm = warm + step * (-k * (warm - room))        # follow the rule for one short step, then look again
    return warm
exact = 20 + 70 * np.exp(-.05 * 30)
print(f"after 30 minutes, exactly: {exact:.3f} degrees\n\nstep, minutes    steps    answer     error")
for step in (10, 5, 1, .5, .1): print(f"{step:13} {round(30 / step):8d} {cool(step):9.3f} {cool(step) - exact:9.3f}")
# A step that is too long does not only make a mistake. It invents things that do not exist.
w, path = 90., []
for _ in range(6): w = w + 50 * (-.05 * (w - 20)); path.append(round(w))
print("\nsteps of 50 minutes:", path)
