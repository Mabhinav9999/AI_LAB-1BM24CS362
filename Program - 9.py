
def is_var(t):
    return t[0].islower()

def walk(t, s):
    while is_var(t) and t in s:
        t = s[t]
    return t

def unify_args(a1, a2, s):
    if len(a1) != len(a2):
        return None

    s = dict(s)

    for x, y in zip(a1, a2):
        x, y = walk(x, s), walk(y, s)

        if x == y:
            continue
        if is_var(x):
            s[x] = y
        elif is_var(y):
            s[y] = x
        else:
            return None

    return s

def sub_lit(lit, s):
    return (lit[0], lit[1], tuple(walk(a, s) for a in lit[2]))

def standardize(clause, tag):
    return [
        (l[0], l[1], tuple(a + tag if is_var(a) else a for a in l[2]))
        for l in clause
    ]

def canonical(clause):
    names = {}
    out = []

    for sign, p, args in clause:
        new = []

        for a in args:
            if is_var(a):
                names.setdefault(a, 'x' + str(len(names)+1))
                new.append(names[a])
            else:
                new.append(a)

        out.append((sign, p, tuple(new)))

    return tuple(sorted(set(out)))

def lit_str(l):
    s = ('' if l[0] else '~') + l[1]
    return s + ('(' + ','.join(l[2]) + ')' if l[2] else '')

def clause_str(c):
    return ' v '.join(lit_str(l) for l in c) if c else '{} (empty clause)'

def resolve(c1, c2):
    a, b = standardize(c1, '1'), standardize(c2, '2')
    results = []

    for l1 in a:
        for l2 in b:
            if l1[0] != l2[0] and l1[1] == l2[1]:
                s = unify_args(l1[2], l2[2], {})

                if s is not None:
                    rest = [
                        sub_lit(l, s) for l in a if l is not l1
                    ] + [
                        sub_lit(l, s) for l in b if l is not l2
                    ]

                    r = canonical(rest)

                    if any(
                        (x[0], x[1], x[2]) == (not y[0], y[1], y[2])
                        for x in r for y in r
                    ):
                        continue

                    results.append(r)

    return results

def prove(kb_clauses, negated_goal, limit=2000):
    clauses = [canonical(c) for c in kb_clauses + [negated_goal]]
    parents = {i: None for i in range(len(clauses))}
    seen = set(clauses)
    i = 0

    while i < len(clauses) and len(clauses) < limit:
        for j in range(i):
            for r in resolve(clauses[i], clauses[j]):
                if r in seen:
                    continue

                seen.add(r)
                clauses.append(r)
                parents[len(clauses)-1] = (j, i)

                if len(r) == 0:
                    return clauses, parents

        i += 1

    return clauses, None

def show_proof(clauses, parents, n_given):
    needed = set()
    stack = [len(clauses)-1]

    while stack:
        k = stack.pop()

        if k not in needed:
            needed.add(k)
            if parents[k]:
                stack.extend(parents[k])

    order = sorted(needed)
    number = {k: n+1 for n, k in enumerate(order)}

    for k in order:
        if parents[k] is None:
            print("C%d: %s [given]" %
                  (number[k], clause_str(clauses[k])))
        else:
            p, q = parents[k]
            print("C%d: %s [resolve C%d and C%d]" %
                  (number[k], clause_str(clauses[k]),
                   number[p], number[q]))

L = lambda sign, p, *args: (sign, p, tuple(args))


# Part (a): First Order Logic

print("Part (a): Prove older(Leela, Oshin) by resolution")
print("Premises (in CNF):")

kb = [
    [L(True, 'Mother', 'Leela', 'Oshin')],
    [L(True, 'Alive', 'Leela')],
    [L(False, 'Mother', 'x', 'y'), L(True, 'Parent', 'x', 'y')],
    [L(False, 'Parent', 'x', 'y'),
     L(False, 'Alive', 'x'),
     L(True, 'Older', 'x', 'y')]
]

for c in kb:
    print(" ", clause_str(c))

goal = [L(False, 'Older', 'Leela', 'Oshin')]

print("Negated goal:", clause_str(goal))
print()

clauses, parents = prove(kb, goal)

if parents is not None:
    show_proof(clauses, parents, len(kb)+1)
    print("Empty clause derived: older(Leela, Oshin) is PROVED")
else:
    print("Cannot be proved")


# Part (b): Propositional Logic

print()
print("-" * 60)

print("Part (b): Prove R (it will rain) by resolution")
print("H = humidity is high, C = sky is cloudy, R = it will rain, T = it is hot")

kb = [
    [L(True, 'H'), L(True, 'C')],
    [L(False, 'C'), L(True, 'R')],
    [L(False, 'H'), L(True, 'T')],
    [L(False, 'T')]
]

goal = [L(False, 'R')]

print("Clauses: H v C, ~C v R, ~H v T, ~T")
print("Negated goal:", clause_str(goal))
print()

clauses, parents = prove(kb, goal)

if parents is not None:
    show_proof(clauses, parents, len(kb)+1)
    print("Empty clause derived: R is PROVED (it will rain)")
else:
    print("Cannot be proved")
