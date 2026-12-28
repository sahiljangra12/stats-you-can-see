from math import sqrt
# A clock made of light: a flash runs up to a mirror and back. The clock moves sideways with the speed v (light = 1).
# Two statements only:  1. moving evenly cannot be noticed from inside   2. light has the same speed for everybody
def slow(v):
    """How long one tick lasts for somebody who watches the clock go by. Height 1, so at rest a tick lasts 2."""
    # half a tick t: the light covers t, the clock v*t sideways, the height is 1.  t*t = 1 + v*v*t*t
    half = 1 / sqrt(1 - v * v)
    assert abs(half**2 - (1 + (v * half)**2)) < 1e-6
    return half

for name, v in (("express train, 300 km/h", 300 / 1.0792528e9), ("satellite, 3.9 km/s", 3.9 / 299792.458), ("half the speed of light", .5), ("90%", .9), ("99.5%", .995)):
    print(f"{name:26s} one second lasts {slow(v):.12f} s")
print("\nsatellite, lost in one day:", round((slow(3.9 / 299792.458) - 1) * 86400 * 1e6, 1), "millionths of a second")
