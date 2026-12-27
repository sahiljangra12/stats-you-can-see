# Two moves one after the other are again one matrix, and the order matters
shear = moves["shear"]
print("first turn, then shear:\n", shear @ turn)
print("first shear, then turn:\n", turn @ shear)
v = np.array([3, 1])
print("same as step by step:", shear @ (turn @ v), (shear @ turn) @ v)

# Undoing a move, and one that cannot be undone
print("\nback again:", np.linalg.inv(shear) @ (shear @ v))
flat = moves["flatten"]
print("two arrows, one result:", flat @ [2, 0], flat @ [0, 1])
print("rank of 'flatten':", np.linalg.matrix_rank(flat))
