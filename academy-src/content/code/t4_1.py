import numpy as np

# Newton's law with the pull of the other planets leaves 43 arcseconds per century unexplained in Mercury's orbit.
# Einstein's law has no number to adjust. What does it give?
G_M, c_ = 1.32712440018e20, 299_792_458.0        # the Sun, and the speed of light
AU, day = 1.495978707e11, 86_400
planets = {"Mercury": (0.38710, 0.20563, 87.969), "Venus": (0.72333, 0.00677, 224.701), "Earth": (1.0, 0.01671, 365.256), "Mars": (1.52368, 0.09339, 686.980)}

def per_century(turn, period):
    return np.degrees(turn) * 3600 * 36_525 / period

einstein = {}
for name, (a, e, T) in planets.items():
    turn = 6 * np.pi * G_M / (c_**2 * a * AU * (1 - e**2))      # radians for each trip around the Sun
    einstein[name] = per_century(turn, T)
    print(f"{name:8s} {einstein[name]:6.2f} arcseconds per century")
