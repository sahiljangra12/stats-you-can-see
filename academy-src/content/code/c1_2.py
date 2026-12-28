# Three ideas are enough: one after the other, again and again, only if
def biggest(numbers):
    best = numbers[0]                 # remember the first
    for n in numbers:                 # look at each one, once
        if n > best: best = n         # better than the best so far? remember it
    return best

print("biggest of 3, 9, 4:", biggest([3, 9, 4]))
print("all below zero    :", biggest([-5, -2, -8]))

def biggest_wrong(numbers):
    best = 0                          # looks harmless
    for n in numbers:
        if n > best: best = n
    return best
print("the hasty version :", biggest_wrong([3, 9, 4]), "and", biggest_wrong([-5, -2, -8]))

# Guess a number from 1 to 1,000,000. Each time you hear "higher" or "lower".
def guesses(secret, low=1, high=1_000_000):
    count = 0
    while True:
        middle = (low + high) // 2; count += 1
        if   middle == secret: return count
        elif middle < secret:  low = middle + 1
        else:                  high = middle - 1
print("one by one, 777,777 needs 777,777 guesses. By halves:", guesses(777_777), " at most:", max(guesses(s) for s in range(1, 1_000_001, 997)))
