# A rival (Hall 1894): perhaps gravity falls off a tiny bit faster than with the square of the distance.
# Then every orbit turns by pi * delta per trip. One free number, chosen to fit Mercury.
measured = {"Mercury": 42.98, "Venus": 8.62, "Earth": 3.84}      # from modern planetary data
delta = np.radians(measured["Mercury"] / 3600) / (36_525 / planets["Mercury"][2]) / np.pi
print(f"exponent that saves Mercury: 2.{round(delta * 1e10):010d}\n")
print("          measured   Einstein   Hall, fitted to Mercury")
for name in measured:
    hall = per_century(np.pi * delta, planets[name][2])
    print(f"{name:8s} {measured[name]:9.2f} {einstein[name]:10.2f} {hall:12.2f}")
