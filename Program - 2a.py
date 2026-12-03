
initial = (1, 2, 5,
           3, 4, 0,
           6, 7, 8)

goal = (1, 4, 2,
        3, 5, 0,
        6, 7, 8)

moves = [-3, 3, -1, 1]

def display(state):
    for i in range(0, 9, 3):
        print(state[i:i+3])
    print()

def dls(start, goal, limit):
    stack = [(start, [], 0)]
    visited = set()

    while stack:
        state, path, depth = stack.pop()

        if state == goal:
            return path

        if depth >= limit:
            continue

        if state in visited:
            continue

        visited.add(state)
        b = state.index(0)

        for d in moves:
            new = b + d

            if new < 0 or new > 8:
                continue

            if d == -1 and b % 3 == 0:
                continue

            if d == 1 and b % 3 == 2:
                continue

            s = list(state)
            s[b], s[new] = s[new], s[b]

            stack.append((tuple(s), path + [d], depth + 1))

    return None

print("Initial State:")
display(initial)

print("Goal State:")
display(goal)

path = dls(initial, goal, 10)

if path is not None:
    print("Goal Found using DLS!")
    print("Number of moves:", len(path))
    print("Moves:", path)
else:
    print("Goal Not Found within depth limit")
