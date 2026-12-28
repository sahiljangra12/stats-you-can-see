import numpy as np
# A matrix is told completely by where it sends the two unit arrows: they are its columns
corners = np.array([[0, 1, 1, 0], [0, 0, 1, 1]])          # a square, one corner in each column
turn = np.array([[0, -1], [1, 0]])
moves = {"stretch": np.array([[2, 0], [0, 1]]), "turn left": turn, "shear": np.array([[1, 1], [0, 1]]),
         "mirror": np.array([[1, 0], [0, -1]]), "flatten": np.array([[1, 2], [0.5, 1]])}
for name, M in moves.items():
    print(f"{name:10s} corners {(M @ corners).T.tolist()}   area x {np.linalg.det(M):+.1f}")
