import numpy as np
# Two coasts, as (longitude, latitude), from Natural Earth. Were they once one?
america = np.array([(-50, 0), (-44.3, -2.7), (-38.5, -3.7), (-35.3, -5.2), (-34.8, -7.5), (-36, -10), (-38, -12.5), (-39, -15), (-39.2, -17.5), (-40.2, -20), (-41.9, -22.5), (-47.9, -25), (-48.6, -27.5), (-50.1, -30), (-52.4, -32.5), (-57.6, -35)], float)
africa = np.array([(-13.2, 8.9), (-11, 6.5), (-7.6, 4.4), (-3, 5), (1.2, 6.1), (4.4, 6.3), (6, 4.3), (8.5, 4.6), (9.8, 2), (9.4, -2), (11.2, -4), (12.5, -6), (13.2, -8), (13.7, -12), (11.8, -16), (11.8, -18), (13, -20), (14.5, -24), (15.8, -28), (18.3, -32), (18.4, -34.2)], float)

def to3d(p): a, b = np.radians(p).T; return np.stack([np.cos(b) * np.cos(a), np.cos(b) * np.sin(a), np.sin(b)], -1)
def turn(v, lon, lat, angle):
    """turn points of the globe around a pole"""
    k = to3d(np.array([[lon, lat]]))[0]; t = np.radians(angle)
    return v * np.cos(t) + np.cross(k, v) * np.sin(t) + np.outer(v @ k, k) * (1 - np.cos(t))
line = np.concatenate([np.linspace(p, q, 20) for p, q in zip(africa, africa[1:])]); shore = to3d(line)
def gap(v): return 6371 * np.arccos(np.clip(v @ shore.T, -1, 1)).min(1)      # km to the nearest place on the African coast

A = to3d(america)
print("today: ", gap(A).mean().round(), "km apart on average")
best = min((np.sqrt((gap(turn(A, lon, lat, w))**2).mean()), lon, lat, w) for lon in range(-60, -10, 2) for lat in range(30, 62, 2) for w in range(40, 72))
print(f"best fit: turn by {best[3]} degrees around the pole at {best[2]} N, {-best[1]} W")
g = gap(turn(A, *best[1:]))
print(f"then:   {g.mean():.0f} km apart on average, {g.max():.0f} at the worst place")
