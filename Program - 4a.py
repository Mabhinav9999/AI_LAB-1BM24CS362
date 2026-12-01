
import random

random.seed(1)

def attack(board, n):
    count = 0
    for i in range(n):
        for j in range(i+1, n):
            if board[i] == board[j]:
                count += 1
            if abs(board[i]-board[j]) == abs(i-j):
                count += 1
    return count

def display(board, n):
    for r in range(n):
        print(' '.join('Q' if board[c] == r else '.' for c in range(n)))
    print()

def hill_climb(board, n):
    step = 0

    while attack(board, n) != 0:
        best_board = board[:]
        min_attack = attack(board, n)

        for col in range(n):
            for row in range(n):
                temp = board[:]
                temp[col] = row
                h = attack(temp, n)

                if h < min_attack:
                    min_attack = h
                    best_board = temp

        if best_board == board:
            return None

        board = best_board
        step += 1
        print("Step", step, ": board =", board, " attacks =", min_attack)

    return board

def n_queen(n):
    board = list(range(n))
    restart = 0

    while True:
        print("Start", restart, ": board =", board, " attacks =", attack(board, n))
        result = hill_climb(board, n)

        if result is not None:
            return result

        print("Stuck at local minimum, random restart")
        board = [random.randint(0, n-1) for _ in range(n)]
        restart += 1

n = 4

print("N-Queens using Hill Climbing, N =", n)
print()

solution = n_queen(n)

print()
print("Solution found:", solution)
print("Number of attacks:", attack(solution, n))
display(solution, n)
