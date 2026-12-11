
import random

def decode(chrom):
    return int(chrom, 2)

def objective(x):
    return (x - 11) ** 2

def fitness(chrom):
    return 1 / (1 + objective(decode(chrom)))

def select(pop):
    total = sum(fitness(c) for c in pop)
    r = random.uniform(0, total)
    s = 0

    for c in pop:
        s += fitness(c)
        if s >= r:
            return c

def crossover(p1, p2):
    k = random.randint(1, 3)
    return p1[:k] + p2[k:], p2[:k] + p1[k:]

def mutate(chrom):
    bits = list(chrom)

    for i in range(len(bits)):
        if random.random() < 0.1:
            bits[i] = '1' if bits[i] == '0' else '0'

    return ''.join(bits)

pop = ['1011', '1001', '1100', '0110']

for gen in range(30):
    new_pop = []

    while len(new_pop) < len(pop):
        p1 = select(pop)
        p2 = select(pop)

        c1, c2 = crossover(p1, p2)

        new_pop.append(mutate(c1))
        if len(new_pop) < len(pop):
            new_pop.append(mutate(c2))

    pop = new_pop

best = max(pop, key=fitness)

print("Best chromosome:", best)
print("Best solution:", decode(best))
print("Minimum fitness value:", objective(decode(best)))
