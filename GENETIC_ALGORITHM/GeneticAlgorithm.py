
import random

def fitness(chrom):
    return int(chrom, 2) ** 2

def select(pop):
    total = sum(fitness(c) for c in pop)
    r = random.uniform(0, total)
    s = 0

    for c in pop:
        s += fitness(c)
        if s >= r:
            return c

def crossover(p1, p2):
    if random.random() < 0.8:
        k = random.randint(1, 4)
        return p1[:k] + p2[k:], p2[:k] + p1[k:]
    return p1, p2

def mutate(chrom):
    bits = list(chrom)

    for i in range(len(bits)):
        if random.random() < 0.1:
            bits[i] = '1' if bits[i] == '0' else '0'

    return ''.join(bits)

# Initial population
pop = ['01101', '11000', '11011', '10001']

for gen in range(20):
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
print("Best X:", int(best, 2))
print("Fitness:", fitness(best))
