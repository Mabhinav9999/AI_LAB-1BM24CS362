
from itertools import product

def implies(a, b):
    return (not a) or b

def iff(a, b):
    return a == b

s1 = lambda m: iff(m['P'], m['Q'])
s2 = lambda m: m['Q'] or m['R']
s3 = lambda m: implies(not m['P'], m['R'])

KB = lambda m: s1(m) and s2(m) and s3(m)

def pl_true(sentence, model):
    return sentence(model)

def tt_check_all(KB, alpha, symbols, model):
    if len(symbols) == 0:
        if pl_true(KB, model):
            return pl_true(alpha, model)
        return True

    p = symbols[0]
    rest = symbols[1:]

    model_true = model.copy()
    model_true[p] = True

    model_false = model.copy()
    model_false[p] = False

    return (tt_check_all(KB, alpha, rest, model_true) and
            tt_check_all(KB, alpha, rest, model_false))

def tt_entails(KB, alpha, symbols):
    return tt_check_all(KB, alpha, symbols, {})

def T(x):
    return 'T' if x else 'F'

symbols = ['P', 'Q', 'R']

print("Knowledge Base: (P <-> Q), (Q v R), (~P -> R)")
print()

print("P Q R | P<->Q QvR ~P->R | KB")
print("-" * 36)

models_of_kb = []

for vals in product([False, True], repeat=3):
    m = dict(zip(symbols, vals))

    print(T(m['P']), T(m['Q']), T(m['R']), "| ",
          T(s1(m)), " ", T(s2(m)), " ", T(s3(m)),
          " |", T(KB(m)))

    if KB(m):
        models_of_kb.append(vals)

print()
print("Models of KB (P, Q, R):",
      [tuple(T(v) for v in x) for x in models_of_kb])
print()

queries = {
    "Q": lambda m: m['Q'],
    "P -> Q": lambda m: implies(m['P'], m['Q']),
    "R -> Q": lambda m: implies(m['R'], m['Q'])
}

for name, alpha in queries.items():
    result = tt_entails(KB, alpha, symbols)
    print("Does KB entail", name, "?",
          "YES" if result else "NO")

print()
print("Validity of (P -> Q) v (Q -> P)")
print("P Q | P->Q Q->P (P->Q)v(Q->P)")

sentence = lambda m: implies(m['P'], m['Q']) or implies(m['Q'], m['P'])

valid = True

for vals in product([False, True], repeat=2):
    m = dict(zip(['P', 'Q'], vals))
    r = sentence(m)
    valid = valid and r

    print(T(m['P']), T(m['Q']), "| ",
          T(implies(m['P'], m['Q'])), " ",
          T(implies(m['Q'], m['P'])), " ", T(r))

print("The sentence is", "VALID" if valid else "not valid")
