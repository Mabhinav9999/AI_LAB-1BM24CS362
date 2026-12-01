
import math
import random

random.seed(5)
n = 8

def cost(board):
    count = 0
    for i in range(n):
        for j in range(i+1, n):
            if board[i] == board[j] or abs(board[i]-board[j]) == abs(i-j):
                count += 1
    return count

def random_neighbour(board):
    nxt = board[:]
    col = random.randint(0, n-1)
    nxt[col] = random.randint(0, n-1)
    return nxt

def display(board):
    for r in range(n):
        print(' '.join('Q' if board[c] == r else '.' for c in range(n)))
    print()

current = [random.randint(0, n-1) for _ in range(n)]
T = 100.0
cooling = 0.99
iteration = 0

print("Initial state:", current, " cost =", cost(current))
display(current)

while T > 0.01:
    if cost(current) == 0:
        break

    nxt = random_neighbour(current)
    delta_E = cost(current) - cost(nxt)

    if delta_E > 0:
        current = nxt
    else:
        p = math.exp(delta_E / T)
        if random.random() < p:
            current = nxt

    iteration += 1

    if iteration % 100 == 0:
        print("Iteration", iteration, " T = %.3f" % T, " cost =", cost(current))

    T = T * cooling

print()
print("Iterations:", iteration, " Final T = %.3f" % T)
print("Final state:", current, " cost =", cost(current))
display(current)

if cost(current) == 0:
    print("Solution found: no queens attack each other")
else:
    print("Solution not found")
