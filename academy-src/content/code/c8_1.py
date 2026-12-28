import hashlib
# A fingerprint of a text. Git gives one to every version of every file.
def finger(kind, body):
    body = body if isinstance(body, bytes) else body.encode()
    return hashlib.sha1(kind.encode() + b" " + str(len(body)).encode() + b"\0" + body).hexdigest()
print("one letter changes everything:")
for t in ("hello world\n", "hello World\n"): print("  ", finger("blob", t)[:12], repr(t))

# A small Git: each version names its files and the version before it.
def history(tables):
    parent, chain = "", []
    for note, table in tables:
        parent = finger("commit", f"file {finger('blob', table)}\nbefore {parent}\n\n{note}")
        chain.append((parent[:7], note))
    return chain
work = [("raw data", "ada 31\nben 28\n"), ("remove a typing error", "ada 31\nben 38\n"), ("add a person", "ada 31\nben 38\ncem 45\n")]
print("\nthe history:"); [print("  ", *v) for v in history(work)]
work[0] = ("raw data", "ada 31\nben 27\n")                      # somebody quietly changes the first version
print("one number changed in the oldest version:"); [print("  ", *v) for v in history(work)]
