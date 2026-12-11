
import random

def f(x):
    return x ** 2

n = 10
T = 100
xmin = -10
xmax = 10

# Initialize wolves
wolves = [
    random.uniform(xmin, xmax)
    for i in range(n)
]

for t in range(T):

    # Identify hierarchy
    wolves.sort(key=f)

    alpha = wolves[0]
    beta = wolves[1]
    delta = wolves[2]

    a = 2 - 2 * t / T

    new_wolves = []

    for x in wolves:
        positions = []

        for leader in [alpha, beta, delta]:

            r1 = random.random()
            r2 = random.random()

            A = 2 * a * r1 - a
            C = 2 * r2

            D = abs(C * leader - x)
            X = leader - A * D

            positions.append(X)

        new_x = sum(positions) / 3

        # Apply boundary constraints
        new_x = max(xmin, min(new_x, xmax))

        new_wolves.append(new_x)

    wolves = new_wolves

best = min(wolves, key=f)

print("Best solution:", round(best, 6))
print("Best fitness:", round(f(best), 6))
