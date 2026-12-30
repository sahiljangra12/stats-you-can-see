# What a satellite sees. Leaves swallow red light and throw back the light beyond red, which we cannot see.
light = {"water": (.04, .02), "bare dry soil": (.25, .30), "young corn": (.12, .32), "dense corn": (.04, .48), "dry straw": (.28, .38), "concrete": (.30, .33)}
green = lambda red, beyond: (beyond - red) / (beyond + red)                          # Tucker, 1979
print("surface          red    beyond red    index")
for k, (x, y) in light.items(): print(f"{k:15s} {x:4.2f} {y:12.2f} {green(x, y):9.2f}")
# Small farms and large pixels. A valley of 3 by 3 kilometres, seen in squares of 10 to 500 metres.
r = np.random.default_rng(52); n = 600; M = np.zeros((n, n), bool); size = []
while M.mean() < .25: h, w = (6 + 14 * r.random(2)).astype(int); i, j = (r.random(2) * (n - 22)).astype(int); M[i:i + h, j:j + w] = True; size.append(h * w * 25 / 1e4)
print(f"\n{len(size)} small fields, usually {np.median(size):.2f} hectares. They cover {M.mean():.0%} of the valley\n\npixel        seen as field    fields that are found    mixed pixels")
for px in (10, 30, 100, 250, 500):
    k = px // 5; m = n // k * k; s = M[:m, :m].reshape(m // k, k, m // k, k).mean((1, 3)); g = green(.25 + (.04 - .25) * s, .30 + (.48 - .30) * s) > .45; back = np.kron(g, np.ones((k, k), bool))
    print(f"{px:4d} m {g.mean():14.0%} {(back & M[:m, :m]).sum() / M[:m, :m].sum():22.0%} {((s > .02) & (s < .98)).mean():17.0%}")
