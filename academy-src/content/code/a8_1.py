import re, math
from collections import Counter
book = open("alice.txt").read(); parts = [" ".join(p.split()) for p in re.split(r"\n\s*\n", book)]; parts = [p for p in parts if len(p) > 80]
words = lambda s: re.findall(r"[a-z]+", s.lower()); bags = [Counter(words(p)) for p in parts]; mean = sum(sum(b.values()) for b in bags) / len(bags)
rare = {w: math.log(1 + (len(bags) - n + .5) / (n + .5)) for w, n in Counter(w for b in bags for w in b).items()}   # a word that is everywhere says nothing
def search(question, k=3):
    """BM25: rare words count more, long passages count less"""
    q = [w for w in words(question) if w in rare]; s = [sum(rare[w] * b[w] * 2.2 / (b[w] + 1.2 * (.25 + .75 * sum(b.values()) / mean)) for w in q) for b in bags]
    return sorted(range(len(bags)), key=lambda i: (-s[i], i))[:k]
print(f"{len(parts)} passages. A question, and what a search finds:\n")
Q = {"What does the Caterpillar smoke?": "hookah", "What is written on the little bottle?": "DRINK ME", "Why is a raven like a writing-desk?": "raven", "What do the gardeners paint red?": "white roses", "How big is the garden that Alice sees through the small passage?": "loveliest garden",
     "Which animal is asleep between the March Hare and the Hatter?": "Dormouse was sitting between", "What did the Queen of Hearts make on a summer day?": "tarts", "What does the Rabbit take out of its waistcoat?": "watch"}
for q, a in Q.items(): f = search(q); r = [a.lower() in parts[i].lower() for i in f]; print(f"{q:66s} {'found at place ' + str(r.index(True) + 1) if any(r) else 'not among the first three'}")
q = "What does the animal with the pipe advise?"; print(f"\n{q}\n   the best passage begins: {parts[search(q)[0]][:70]}...")
