
import random

def f(x):
    return x ** 2

n = 10
w = 0.5
c1 = 1.5
c2 = 1.5

x = [random.uniform(-10, 10) for i in range(n)]
v = [0] * n

pbest = x.copy()
gbest = min(pbest, key=f)

for t in range(100):
    for i in range(n):
        r1 = random.random()
        r2 = random.random()

        v[i] = (w * v[i]
                + c1 * r1 * (pbest[i] - x[i])
                + c2 * r2 * (gbest - x[i]))

        x[i] = x[i] + v[i]

        if f(x[i]) < f(pbest[i]):
            pbest[i] = x[i]

    gbest = min(pbest, key=f)

print("Best solution:", round(gbest, 6))
print("Best fitness:", round(f(gbest), 6))
