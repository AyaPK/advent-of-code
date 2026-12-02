instructions = open("input.txt").readlines()[0]

vals = {
    "r": ["o", "y", "g", "b", "v", "r"],
    "o": ["y", "g", "b", "v", "r", "o"],
    "y": ["g", "b", "v", "r", "o", "y"],
    "g": ["b", "v", "r", "o", "y", "g"],
    "b": ["v", "r", "o", "y", "g", "b"],
    "v": ["r", "o", "y", "g", "b", "v"],
}

steps = 0
prev = "r"

for i in instructions:
    steps += (vals[prev].index(i)+1)
    prev = i
print(steps)
