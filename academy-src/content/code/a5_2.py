# what does attention know about word order? shuffle the words and look
perm = np.array([3, 0, 4, 1, 2])
out1, _ = attention(x @ WQ, x @ WK, x @ WV)
out2, _ = attention(x[perm] @ WQ, x[perm] @ WK, x[perm] @ WV)
print("same results, only shuffled:", np.allclose(out1[perm], out2))
