import random

def fitness(p):
    return p[0]**2 + p[1]**2


rows, cols = 4, 4

grid = [
    [[random.uniform(-10, 10) for _ in range(2)] for j in range(cols)]
    for i in range(rows)
]

for _ in range(100):

    new_grid = [[p[:] for p in row] for row in grid]

    for i in range(rows):
        for j in range(cols):

            neighbors = [
                grid[x][y]
                for x, y in [
                    (i-1, j), (i+1, j), (i, j-1), (i, j+1)
                ]
                if 0 <= x < rows and 0 <= y < cols
            ]

            best = min(neighbors + [grid[i][j]], key=fitness)

            new = [
                best[k] + random.uniform(-0.5, 0.5)
                for k in range(2)
            ]

            new = [max(-10, min(10, v)) for v in new]

            if fitness(new) < fitness(grid[i][j]):
                new_grid[i][j] = new

    grid = new_grid

best = min(
    [p for row in grid for p in row],
    key=fitness
)
print("Somagutta Rakshitha Reddy _1BF24CS296")
print("Best solution:", best)
print("Minimum value:", fitness(best))
