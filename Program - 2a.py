initial = (1, 2, 5,
           3, 4, 0,
           6, 7, 8)

goal = (1, 4, 2,
        3, 5, 0,
        6, 7, 8)

moves = {'Up': -3, 'Down': 3, 'Left': -1, 'Right': 1}

def display(state):
    for r in range(0, 9, 3):
        print(' '.join(str(x) if x != 0 else '_' for x in state[r:r+3]))
    print()

def get_successors(state):
    result = []
    b = state.index(0)

    for name, d in moves.items():
        if name == 'Up' and b < 3:
            continue
        if name == 'Down' and b > 5:
            continue
        if name == 'Left' and b % 3 == 0:
            continue
        if name == 'Right' and b % 3 == 2:
            continue

        s = list(state)
        s[b], s[b+d] = s[b+d], s[b]
        result.append((name, tuple(s)))

    return result

def dfs(initial, goal, max_depth=10):
    stack = [(initial, [], [initial])]
    visited = set()
    expanded = 0

    while stack:
        state, path, states = stack.pop()

        if state == goal:
            return path, states, expanded

        if state in visited or len(path) >= max_depth:
            continue

        visited.add(state)
        expanded += 1

        for name, new_state in reversed(get_successors(state)):
            if new_state not in visited:
                stack.append((new_state, path + [name], states + [new_state]))

    return None, None, expanded

print("Initial state:")
display(initial)

print("Goal state:")
display(goal)

path, states, expanded = dfs(initial, goal)

if path is None:
    print("Goal not found")
else:
    print("Goal found using DFS!")
    print("Nodes expanded:", expanded)
    print("Number of moves:", len(path))
    print("Moves:", ' -> '.join(path))
    print()

    for i, s in enumerate(states):
        print("Step", i, "" if i == 0 else "(" + path[i-1] + ")")
        display(s) give easier code
