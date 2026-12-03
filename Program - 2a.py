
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

def dfs(start, goal):
    stack = [(start, [])]
    visited = set()

    while stack:
        state, path = stack.pop()

        if state == goal:
            return path

        if state in visited:
            continue

        visited.add(state)
        b = state.index(0)

        for d in moves:
            new = b + d

            if 0 <= new < 9:
                if (d == -1 and b % 3 == 0) or (d == 1 and b % 3 == 2):
                    continue

                s = list(state)
                s[b], s[new] = s[new], s[b]

                stack.append((tuple(s), path + [d]))

    return None

print("Initial State:")
display(initial)

path = dfs(initial, goal)

if path:
    print("Goal Found!")
    print("Number of moves:", len(path))
else:
    print("Goal Not Found")
