
import math

tree = [[3, 5], [6, 7], [1, 2], [0, -1]]
pruned = []

def is_terminal(node):
    return not isinstance(node, list)

def evaluation(node):
    return node

def alpha_beta(node, depth, alpha, beta, maximizing, name='Root'):
    if depth == 0 or is_terminal(node):
        return evaluation(node)

    if maximizing:
        max_eval = -math.inf

        for i, child in enumerate(node):
            child_name = "Min" + str(i + 1)
            print(" " * (2 - depth) + name + " (MAX): visiting", child_name,
                  "alpha =", alpha, "beta =", beta)

            eval_ = alpha_beta(child, depth - 1, alpha, beta, False, child_name)
            max_eval = max(max_eval, eval_)
            alpha = max(alpha, eval_)

            print(" " * (2 - depth) + name + " (MAX): value from", child_name,
                  "=", eval_, "-> alpha =", alpha)

            if beta <= alpha:
                print(" " * (2 - depth) + "PRUNED remaining children of", name)
                break

        return max_eval

    else:
        min_eval = math.inf

        for j, child in enumerate(node):
            print(" " * (2 - depth) + name + " (MIN): leaf value =", child,
                  "alpha =", alpha, "beta =", beta)

            eval_ = alpha_beta(child, depth - 1, alpha, beta, True, name)
            min_eval = min(min_eval, eval_)
            beta = min(beta, eval_)

            if beta <= alpha:
                skipped = node[j + 1:]
                print(" " * (2 - depth) + "beta <= alpha : PRUNED leaves",
                      skipped if skipped else "(none left)")
                pruned.extend(skipped)
                break

        return min_eval

print("Game tree (leaves of Min1..Min4):", tree)
print()

best = alpha_beta(tree, 2, -math.inf, math.inf, True)

print()
print("Value of the root (MAX node) =", best)
print("Pruned leaves =", pruned)
