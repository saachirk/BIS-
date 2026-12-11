
import random

# Distance matrix
d = [
    [0, 10, 15, 20],
    [10, 0, 35, 25],
    [15, 35, 0, 30],
    [20, 25, 30, 0]
]

n = 4
ants = 10
iterations = 50

alpha = 1
beta = 2
rho = 0.5
Q = 100

pheromone = [[1] * n for i in range(n)]
visibility = [[0] * n for i in range(n)]

for i in range(n):
    for j in range(n):
        if d[i][j] != 0:
            visibility[i][j] = 1 / d[i][j]

best_tour = None
best_distance = float('inf')

for t in range(iterations):
    for ant in range(ants):

        start = random.randint(0, n - 1)
        tour = [start]

        while len(tour) < n:
            i = tour[-1]
            choices = [j for j in range(n)
                       if j not in tour]

            weights = [
                (pheromone[i][j] ** alpha) *
                (visibility[i][j] ** beta)
                for j in choices
            ]

            next_city = random.choices(
                choices, weights=weights
            )[0]

            tour.append(next_city)

        tour.append(start)

        distance = sum(
            d[tour[i]][tour[i + 1]]
            for i in range(n)
        )

        if distance < best_distance:
            best_distance = distance
            best_tour = tour[:]

        # Evaporation and pheromone update
        for i in range(n):
            for j in range(n):
                pheromone[i][j] *= (1 - rho)

        for i in range(n):
            a = tour[i]
            b = tour[i + 1]
            pheromone[a][b] += Q / distance
            pheromone[b][a] += Q / distance

print("Best Tour:", best_tour)
print("Shortest Distance:", best_distance)
