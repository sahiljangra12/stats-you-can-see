import hashlib
# A container image is made of layers. Each one gets its name from what is in it and from the layer below.
SEC = {"system": 40, "packages": 180, "program": 3, "data": 60}; MB = {"system": 80, "packages": 900, "program": 1, "data": 300}
def build(order, content, store):
    """builds only what is not there yet"""
    name = ""; t = 0; new = 0
    for step in order:
        name = hashlib.sha256((name + step + content[step]).encode()).hexdigest()[:12]
        if name not in store: store[name] = MB[step]; t += SEC[step]; new += MB[step]
    return t, new
good, bad = ["system", "packages", "data", "program"], ["system", "program", "packages", "data"]
print("working day: twenty small changes of the program, and one of the packages\n\norder of the layers                          first time    a small change    whole day    sent")
for name, order in (("what changes often comes last", good), ("the program comes first", bad)):
    store = {}; c = {k: "1" for k in SEC}; first, _ = build(order, c, store); T = S = 0; one = None
    for i in range(20): c["program"] = f"v{i + 2}"; t, s = build(order, c, store); one = one or t; T += t; S += s
    c["packages"] = "2"; t, s = build(order, c, store); T += t; S += s; print(f"{name:42s} {first:8d} s {one:15d} s {T / 60:9.0f} min {S / 1000:6.1f} GB")
store = {}; [build(["system", "packages", "data", "program"], dict(system="1", packages="1", data="1", program=f"service {i}"), store) for i in range(12)]
print(f"\ntwelve services on the same ground: {12 * sum(MB.values()) / 1000:.1f} GB if each is stored on its own, {sum(store.values()) / 1000:.2f} GB in layers")
a = hashlib.sha256(b"packages 1.0").hexdigest()[:12]; b = hashlib.sha256(b"packages 1.0 ").hexdigest()[:12]; print(f"one more space changes the name: {a}  {b}")
