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
        print(' '.join(str(x) if x != 0 else '_' for x in 
state[r:r+3])) 
    print() 
 
def misplaced_tiles(state, goal): 
    count = 0 
    for i in range(9): 
        if state[i] != 0 and state[i] != goal[i]: 
            count += 1 
    return count 
 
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
    pq = [(misplaced_tiles(initial, goal), 0, initial)]
    parent = {initial: (None, None)}
    cost = {initial: 0}
    visited = set()

    while pq:
        f, g, state = heapq.heappop(pq)

        if state in visited:
            continue

        print("Expand: g =", g, "h =", f-g, "f =", f)
        display(state)

        if state == goal:
            path = []
            while parent[state][0] is not None:
                prev, move = parent[state]
                path.append(move)
                state = prev
            return path[::-1]

        visited.add(state)

        for move, next_state in get_successors(state):
            new_g = g + 1

            if next_state not in cost or new_g < cost[next_state]:
                cost[next_state] = new_g
                h = misplaced_tiles(next_state, goal)
                parent[next_state] = (state, move)
                heapq.heappush(pq, (new_g + h, new_g, next_state))

    return None 
print("Initial state:") 
display(initial) 
 

print("Goal state:") 
display(goal) 
print("h(initial) =", misplaced_tiles(initial, goal)) 
print() 
solution = a_star(initial, goal) 
if solution is not None: 
print("Goal found") 
print("Number of moves:", len(solution)) 
print("Moves:", ' -> '.join(solution)) 
else: 
print("Solution not found")
