
import heapq

initial = (1, 2, 3,
           4, 0, 6,
           7, 5, 8)

goal = (1, 2, 3,
        4, 5, 6,
        7, 8, 0)

moves = {'Up': -3, 'Down': 3, 'Left': -1, 'Right': 1}

def display(state):
    for r in range(0, 9, 3):
        print(' '.join(str(x) if x != 0 else '_' for x in state[r:r+3]))
    print()

def manhattan_distance(state, goal):
    distance = 0

    for t in range(1, 9):
        current_row, current_col = divmod(state.index(t), 3)
        goal_row, goal_col = divmod(goal.index(t), 3)
        distance += abs(current_row-goal_row) + abs(current_col-goal_col)

    return distance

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

def a_star(initial, goal):
    g = {initial: 0}
    f = {initial: manhattan_distance(initial, goal)}
    parent = {initial: (None, None)}

    open_list = [(f[initial], 0, initial)]
    counter = 1
    closed = set()

    while open_list:
        fn, _, n = heapq.heappop(open_list)

        if n in closed:
            continue

        print("Expand: g =", g[n], "h =", fn-g[n], "f =", fn)
        display(n)

        if n == goal:
            path = []
            while parent[n][0] is not None:
                n, mv = parent[n]
                path.append(mv)
            return list(reversed(path))

        closed.add(n)

        for mv, s in get_successors(n):
            new_g = g[n] + 1

            if s not in g or new_g < g[s]:
                g[s] = new_g
                f[s] = g[s] + manhattan_distance(s, goal)
                parent[s] = (n, mv)
                heapq.heappush(open_list, (f[s], counter, s))
                counter += 1

    return None

print("Initial state:")
display(initial)

print("Goal state:")
display(goal)

print("h(initial) =", manhattan_distance(initial, goal))
print()

solution = a_star(initial, goal)

if solution is not None:
    print("Goal found")
    print("Number of moves:", len(solution))
    print("Moves:", ' -> '.join(solution))
else:
    print("Solution not found")
