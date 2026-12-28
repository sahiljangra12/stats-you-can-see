import numpy as np
# London, 1950. Doll and Hill, men: 649 with lung cancer, 649 of the same age with other diseases. Who had smoked?
sick_yes, sick_no, other_yes, other_no = 647, 2, 622, 27
print(f"never smoked: {sick_no / 649:.1%} of the men with lung cancer, {other_no / 649:.1%} of the others")
ratio = (sick_yes / sick_no) / (other_yes / other_no)
spread = np.sqrt(1 / sick_yes + 1 / sick_no + 1 / other_yes + 1 / other_no)
low, high = ratio * np.exp(-1.96 * spread), ratio * np.exp(1.96 * spread)
print(f"odds ratio {ratio:.1f}, and with 95% confidence between {low:.1f} and {high:.0f}")

# If smoking does it, more smoking should do more
amount = ["1 to 4", "5 to 14", "15 to 24", "25 to 49", "50 or more"]
sick, other = np.array([33, 250, 196, 136, 32]), np.array([55, 293, 190, 71, 13])
print("\ncigarettes a day   odds, compared with 1 to 4")
for a, o in zip(amount, (sick / other) / (sick[0] / other[0])): print(f"{a:17s} {o:8.1f}  " + "#" * int(round(o * 8)))
