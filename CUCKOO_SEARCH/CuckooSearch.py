
import random

def f(x):
    return x ** 2

def levy():
    u = random.gauss(0, 1)
    v = random.gauss(0, 1)
    return u / (abs(v) ** (1 / 1.5) + 1e-10)

n = 10
pa = 0.25
alpha = 0.1
xmin = -10
xmax = 10

nests = [
    random.uniform(xmin, xmax)
    for i in range(n)
]

fitness = [f(x) for x in nests]

best = min(nests, key=f)

for t in range(100):

    for i in range(n):
        step = levy()
        new = nests[i] + alpha * step

        new = max(xmin, min(new, xmax))

        if f(new) < fitness[i]:
            nests[i] = new
            fitness[i] = f(new)

    # Abandon worst nests
    for i in range(n):
        if random.random() < pa:
            nests[i] = random.uniform(xmin, xmax)
            fitness[i] = f(nests[i])

    best = min(nests, key=f)

print("Best solution:", round(best, 6))
print("Best fitness:", round(f(best), 6))
