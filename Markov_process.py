import random

random.seed(0)

transitions = {
    ('A', 'A'): [('A', 0.7), ('B', 0.3)],
    ('A', 'B'): [('A', 0.4), ('B', 0.6)],
    ('B', 'A'): [('A', 0.5), ('B', 0.5)],
    ('B', 'B'): [('A', 0.2), ('B', 0.8)]
}

state1 = 'A'
state2 = 'B'

sequence = [state1, state2]

for i in range(10):
    choices = transitions[(state1, state2)]
    r = random.random()
    cumulative = 0

    for state, probability in choices:
        cumulative += probability

        if r <= cumulative:
            next_state = state
            break

    sequence.append(next_state)
    state1 = state2
    state2 = next_state

print("Second-Order Markov Process:")
print(sequence)