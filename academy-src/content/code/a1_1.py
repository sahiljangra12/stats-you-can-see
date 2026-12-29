from collections import deque
# Eight tiles in a frame of nine places. A state is a line of nine characters, 0 is the gap.
GOAL = "123456780"
def moves(s):
    i = s.index("0"); x, y = i % 3, i // 3
    for dx, dy in ((0, -1), (0, 1), (-1, 0), (1, 0)):
        if 0 <= x + dx < 3 and 0 <= y + dy < 3: j = i + dx + 3 * dy; t = list(s); t[i], t[j] = t[j], t[i]; yield "".join(t)
far = {GOAL: 0}; queue = deque([GOAL])                           # look at everything, one move further each time
while queue:
    s = queue.popleft()
    for t in moves(s):
        if t not in far: far[t] = far[s] + 1; queue.append(t)
print(f"positions that can be reached: {len(far):,d} of {362880:,d}, just one half")
most = max(far.values()); print("hardest ones:", most, "moves,", [s for s in far if far[s] == most])
print("two tiles exchanged, 123456870:", far.get("123456870", "cannot be solved, however long you try"))
