# 100 patients with ten pictures each. The disease leaves no trace at all, but every body looks a little different.
r = np.random.default_rng(3)
body = r.normal(0, 1, (100, 20)); ill = (np.argsort(r.random(100)) < 50).astype(int)
who = np.repeat(np.arange(100), 10)
pictures = body[who] + r.normal(0, .5, (1000, 20)); label = ill[who]

def nearest(tr, te):
    """a new picture gets the label of the most similar known one"""
    d = ((pictures[te][:, None] - pictures[tr][None])**2).sum(2)
    return (label[tr][d.argmin(1)] == label[te]).mean()
rows = np.argsort(r.random(1000)) < 800
people = np.argsort(r.random(100)) < 80
print(f"pictures divided by lot: {nearest(rows, ~rows):.0%} right")
print(f"patients divided by lot: {nearest(people[who], ~people[who]):.0%} right")

# A hospital mark in the corner of the picture. In the data, one hospital sent mostly sick people.
def world(agree, n=4000):
    y = (r.random(n) < .5).astype(int); mark = np.where(r.random(n) < agree, y, 1 - y)
    lung = y + r.normal(0, 1.5, n)
    return np.column_stack([np.ones(n), mark, lung]), y
X, y = world(.95); w = np.linalg.lstsq(X, y, rcond=None)[0]
print("\nshare of right answers         model with the mark   model without")
v = np.linalg.lstsq(X[:, [0, 2]], y, rcond=None)[0]
for name, a in (("same hospitals", .95), ("new hospital, mark means nothing", .5)):
    Z, z = world(a)
    print(f"{name:33s} {((Z @ w > .5) == z).mean():14.0%} {((Z[:, [0, 2]] @ v > .5) == z).mean():15.0%}")
