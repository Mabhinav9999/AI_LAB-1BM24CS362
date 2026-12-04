
initial = (1, 2, 5,
           3, 4, 0,
           6, 7, 8)

goal = (1, 4, 2,
        3, 5, 0,
        6, 7, 8)

moves = {'Up': -3, 'Down': 3, 'Left': -1, 'Right': 1}

def display(state):
    for i in range(0, 9, 3):
        print(state[i:i+3])
    print()

def dls(state, goal, depth, visited, path, states):

    if state == goal:
        return path, states

    if depth == 0:
        return None

    visited.add(state)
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
        new_state = tuple(s)

        if new_state not in visited:
            result = dls(new_state, goal, depth-1,
                         visited, path+[name], states+[new_state])

            if result:
                return result

    visited.remove(state)
    return None

def ids(initial, goal, max_depth=30):

    for depth in range(max_depth+1):
        result = dls(initial, goal, depth, set(), [], [initial])

        if result:
            return result[0], result[1], depth

    return None, None, -1

print("Initial State:")
display(initial)

print("Goal State:")
display(goal)

path, states, depth = ids(initial, goal)

if path is None:
    print("Goal not found")
else:
    print("Goal Found using IDS!")
    print("Depth:", depth)
    print("Number of moves:", len(path))
    print("Moves:", ' -> '.join(path))

    for i, s in enumerate(states):
        print("Step", i)
        display(s)
