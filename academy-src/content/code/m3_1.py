# A function gives every input exactly one output. It may be a table and needs no formula.
capital = {"India": "New Delhi", "France": "Paris", "Kenya": "Nairobi"}
speaks = [("India", "Hindi"), ("India", "English"), ("Kenya", "English"), ("France", "French")]

def is_function(pairs):
    first = [a for a, _ in pairs]
    return len(first) == len(set(first))

print("country -> capital is a function: ", is_function(list(capital.items())))
print("country -> language is a function:", is_function(speaks))

def describe(f, targets):
    hit = list(f.values())
    return dict(one_to_one=len(set(hit)) == len(hit), reaches_all=set(hit) == set(targets))

seats = {"Ana": 1, "Ben": 2, "Cem": 2}
print("\nseats:", describe(seats, {1, 2, 3}))
print("capitals:", describe(capital, set(capital.values())))
print("turned around:", {v: k for k, v in capital.items()})
