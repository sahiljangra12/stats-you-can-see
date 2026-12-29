# From noise to a shape. 200 points on a spiral. Add noise until nothing is left. Then learn to walk back.
r = np.random.default_rng(93); g = lambda n: np.sqrt(-2 * np.log(1 - r.random((n, 2)))) * np.cos(2 * np.pi * r.random((n, 2)))
a = 1 + 8 * np.sqrt(r.random(200)); data = np.column_stack([a * np.cos(a), a * np.sin(a)]) / 9 * 1.5
S = np.geomspace(3, .01, 60)                                                     # so much noise, from much to hardly any
def clean(x, s, width):                                                          # the best guess of the point behind the noise
    w = -((x[:, None] - data) ** 2).sum(2) / 2 / (s ** 2 + width ** 2); w = np.exp(w - w.max(1, keepdims=True)); w /= w.sum(1, keepdims=True)
    return (w @ data * s ** 2 + x * width ** 2) / (s ** 2 + width ** 2)
def make(n, width):
    x = S[0] * g(n)
    for s, z in zip(S, S[1:]): x = x + (z / s - 1) * (x - clean(x, s, width))     # go a little towards the guess
    return x
t = np.linspace(1, 9, 4000); line = np.column_stack([t * np.cos(t), t * np.sin(t)]) / 9 * 1.5
far = lambda x, y: np.sqrt(((x[:, None] - y) ** 2).sum(2)).min(1)
print("                          distance to the spiral    to the nearest learned point    copies")
start = S[0] * g(1000)
for name, x in (("noise", start), ("exact memory", make(1000, 1e-4)), ("a little blurred", make(1000, .05)), ("very blurred", make(1000, .4))): print(f"{name:24s} {np.median(far(x, line)):19.3f} {np.median(far(x, data)):28.3f} {(far(x, data) < .015).mean():15.0%}")
