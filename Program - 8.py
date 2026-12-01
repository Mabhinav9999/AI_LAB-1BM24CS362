
# Part (a): Tommy is a carnivore

facts = {
    ('Barks', 'Tommy'),
    ('FourLegs', 'Tommy'),
    ('SharpTeeth', 'Tommy')
}

rules = [
    ([('Barks', 'x'), ('FourLegs', 'x')], ('Dog', 'x')),
    ([('Feathers', 'x'), ('LaysEggs', 'x')], ('Bird', 'x')),
    ([('Dog', 'x')], ('Mammal', 'x')),
    ([('Mammal', 'x'), ('SharpTeeth', 'x')], ('Carnivore', 'x')),
    ([('Bird', 'x')], ('Fly', 'x'))
]

goal = ('Carnivore', 'Tommy')

def show(f):
    return f[0] + '(' + f[1] + ')'

def forward_chaining(facts, rules, goal):
    facts = set(facts)
    individuals = {f[1] for f in facts}
    step = 0

    new_fact_added = True

    while new_fact_added:
        new_fact_added = False

        for i, (premises, conclusion) in enumerate(rules, 1):
            for c in individuals:
                if all((p[0], c) in facts for p in premises):
                    new = (conclusion[0], c)

                    if new not in facts:
                        facts.add(new)
                        step += 1

                        known = ' ^ '.join(
                            show((p[0], c)) for p in premises
                        )

                        print("Step", step, ": Rule", i, ":",
                              known, "=>", show(new))

                        new_fact_added = True

                        if new == goal:
                            return True, facts

    return goal in facts, facts

print("Facts:", ', '.join(show(f) for f in sorted(facts)))
print("Goal :", show(goal))
print()

result, final_facts = forward_chaining(facts, rules, goal)

print()

if result:
    print("Goal reached: Tommy is a carnivore (proved)")
else:
    print("Goal cannot be proved")

print("All facts:", ', '.join(show(f) for f in sorted(final_facts)))


# Part (b): Propositional Logic Proof

print()
print("-" * 60)

print("Part (b): Prove (B v D) ^ C")
print("KB = {((A v B) => C) ^ (B v ~D), A ^ D}")
print()

steps = [
    ("1", "((A v B) => C) ^ (B v ~D)", "given"),
    ("2", "A ^ D", "given"),
    ("3", "(A v B) => C", "And elimination on 1"),
    ("4", "A", "And elimination on 2"),
    ("5", "D", "And elimination on 2"),
    ("6", "A v B", "Or introduction on 4"),
    ("7", "C", "Modus Ponens on 3 and 6"),
    ("8", "B v D", "Or introduction on 5"),
    ("9", "(B v D) ^ C", "And introduction on 8 and 7")
]

for n, sentence, reason in steps:
    print(n + ".", sentence.ljust(30), "-", reason)

print()

# Truth table verification

from itertools import product

entails = True

for A, B, C, D in product([False, True], repeat=4):
    kb = ((not (A or B)) or C) and (B or not D) and (A and D)

    if kb and not ((B or D) and C):
        entails = False

print("Truth table check: KB entails (B v D) ^ C ?",
      "YES" if entails else "NO")

print("(B v D) ^ C is proved")
