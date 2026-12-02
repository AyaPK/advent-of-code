from collections import Counter

instructions = open("input.txt").readlines()[0]

vals = {
    "r": ["o", "y", "g", "b", "v", "r"],
    "o": ["y", "g", "b", "v", "r", "o"],
    "y": ["g", "b", "v", "r", "o", "y"],
    "g": ["b", "v", "r", "o", "y", "g"],
    "b": ["v", "r", "o", "y", "g", "b"],
    "v": ["r", "o", "y", "g", "b", "v"],
}

remaining = Counter(instructions)
steps = 0
prev = "r"

while any(remaining.values()):
    c = next(c for c in vals[prev][::-1] if remaining[c])
    steps += vals[prev].index(c) + 1
    remaining[c] -= 1
    prev = c

print(steps)