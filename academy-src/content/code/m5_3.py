# Three recipes and three shopping bills. What does one kilo of flour, sugar and butter cost?
recipes = np.array([[1.0, 0.2, 0.3], [0.5, 0.5, 0.5], [2.0, 0.1, 0.2]])      # kilos in each recipe
bills = np.array([4.10, 6.00, 4.10])
price = np.linalg.solve(recipes, bills)
print("prices:", price.round(2), " check:", (recipes @ price).round(2))

# Now a fourth-hand copy: the third recipe is almost a mixture of the other two
near = recipes.copy(); near[2] = recipes[0] + recipes[1] + [0, 0, 0.01]
bill = near @ price
for cents in (0, 1, 5):
    p = np.linalg.solve(near, bill + [0, 0, cents / 100])
    print(f"third bill wrong by {cents} cents -> prices {p.round(2)}")
print("condition number:", round(np.linalg.cond(recipes), 1), "and", round(np.linalg.cond(near)))
