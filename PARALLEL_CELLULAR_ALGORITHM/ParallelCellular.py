
import random

def f(x):
    return x ** 2

N = 10
T = 100
L = -10
U = 10
alpha = 0.1

# Initialize cells
x = [
    random.uniform(L, U)
    for i in range(N)
]

fitness = [f(x[i]) for i in range(N)]

for t in range(T):

    new_x = x.copy()

    # Update each cell
    for i in range(N):

        # Find neighbours
        left = (i - 1) % N
        right = (i + 1) % N

        neighbours = [left, right]

        # Find best neighbour
        best = min(neighbours, key=lambda j: fitness[j])

        x_nbest = x[best]

        r = random.random()

        # Update position
        new_x[i] = (
            x[i] + alpha + r * (x_nbest - x[i])
        )

        # Apply boundary constraints
        new_x[i] = max(L, min(U, new_x[i]))

    # Evaluate new positions
    for i in range(N):
        new_fitness = f(new_x[i])

        if new_fitness < fitness[i]:
            x[i] = new_x[i]
            fitness[i] = new_fitness

best = min(x, key=f)

print("Best solution:", round(best, 6))
print("Best fitness:", round(f(best), 6))
