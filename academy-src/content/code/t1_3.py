from math import exp
# Muons are born high in the air and live 2.2 millionths of a second on average.
# Frisch and Smith counted them in 1963: about 563 in an hour on Mount Washington, about 412 near the sea.
height, light, life = 1917, 299.792458, 2.197          # metres, metres per microsecond, microseconds
top, sea = 563, 412
v = 0.9952                                             # their speed on the mountain
time = height / (v * light)
print(f"the way down lasts {time:.2f} microseconds, that is {time / life:.1f} lifetimes")

print(f"if time is the same for all    : {top * exp(-time / life):4.0f} should arrive")
print(f"if moving clocks run slow      : {top * exp(-time / slow(v) / life):4.0f}   (tick {slow(v):.1f} times as long)")
# They lose speed in the air. Near the sea it is about 0.989, so take the middle of the two factors.
middle = (slow(v) + slow(0.989)) / 2
print(f"the same, slowed by the air    : {top * exp(-time / middle / life):4.0f}   (tick {middle:.1f} times as long)")
print(f"counted                        : {sea:4d}")
