
import random

# Distance matrix
dist = [
    [0, 10, 20, 30],
    [10, 0, 25, 15],
    [20, 25, 0, 15],
    [30, 15, 15, 0]
]

n = len(dist)

# Parameters
ants = 100
iterations = 100
alpha = 1
beta = 2
rho = 0.5
Q = 100

# Initialize pheromone and visibility
pheromone = [[1 for j in range(n)] for i in range(n)]
visibility = [
    [0 if dist[i][j] == 0 else 1 / dist[i][j]
     for j in range(n)]
    for i in range(n)
]

best_tour = None
best_distance = float('inf')

for iteration in range(iterations):

    for ant in range(ants):

        start = random.randrange(n)
        tour = [start]
        unvisited = list(range(n))
        unvisited.remove(start)

        while unvisited:

            current = tour[-1]

            probabilities = []
            for city in unvisited:
                p = (pheromone[current][city] ** alpha *
                     visibility[current][city] ** beta)
                probabilities.append(p)

            total = sum(probabilities)
            probabilities = [p / total for p in probabilities]

            next_city = random.choices(
                unvisited, weights=probabilities
            )[0]

            tour.append(next_city)
            unvisited.remove(next_city)

        tour.append(start)

        length = sum(
            dist[tour[i]][tour[i + 1]]
            for i in range(n)
        )

        if length < best_distance:
            best_distance = length
            best_tour = tour[:]

        # Pheromone evaporation
        for i in range(n):
            for j in range(n):
                pheromone[i][j] *= (1 - rho)

        # Pheromone deposit
        for i in range(n):
            a = tour[i]
            b = tour[i + 1]
            pheromone[a][b] += Q / length
            pheromone[b][a] += Q / length
print("Somagutta Rakshitha Reddy_1BF24CS296")
print("Best Tour:", best_tour)
print("Shortest Distance:", best_distance)
