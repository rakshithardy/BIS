import random
# Parameters
POP_SIZE = 10
MAX_GENERATIONS = 50
CHROMOSOME_LENGTH = 4
PC = 0.8          # Crossover probability
PM = 0.1          # Mutation probability
# Objective function (minimization)
def objective(x):
    return 0.05 + (x - 11)**2
# Fitness function
def fitness(x):
    return 1 / (1 + objective(x))
# Convert chromosome into decimal value
def decode(chromosome):
    return int("".join(map(str, chromosome)), 2)
# Generate initial population
population = [
    [random.randint(0, 1) for _ in range(CHROMOSOME_LENGTH)]
    for _ in range(POP_SIZE)
]
# Include chromosome representing x = 11

# Find best solution
best_chromosome = None
best_value = float('inf')
# Evolutionary process
for generation in range(MAX_GENERATIONS):
    # Express chromosomes
    values = [decode(ch) for ch in population]
    # Evaluate fitness
    fitness_values = [fitness(x) for x in values]
    # Update best solution
    for i in range(POP_SIZE):
        if objective(values[i]) < best_value:
            best_value = objective(values[i])
            best_chromosome = population[i][:]
    # Selection probability
    total_fitness = sum(fitness_values)
    probabilities = [
        f / total_fitness for f in fitness_values
    ]
    # Select parents using roulette wheel selection
    parents = random.choices(
        population,
        weights=probabilities,
        k=POP_SIZE
    )
    # Generate new population
    offspring = []
    for i in range(0, POP_SIZE, 2):
        parent1 = parents[i][:]
        parent2 = parents[(i + 1) % POP_SIZE][:]
        # Crossover
        if random.random() < PC:
            point = random.randint(1, CHROMOSOME_LENGTH - 1)
            child1 = parent1[:point] + parent2[point:]
            child2 = parent2[:point] + parent1[point:]
        else:
            child1 = parent1[:]
            child2 = parent2[:]
        # Mutation
        for child in [child1, child2]:
            for j in range(CHROMOSOME_LENGTH):
                if random.random() < PM:
                    child[j] = 1 - child[j]
        offspring.extend([child1, child2])
    # Generate new population
    population = offspring[:POP_SIZE]
    # Elitism: preserve best chromosome
    population[0] = best_chromosome[:]
# Final result
best_x = decode(best_chromosome)
print("Somagutta Rakshitha Reddy _1BF24CS296")
print("OPTIMIZATION USING GENE EXPRESSION ALGORITHM")
print("Best chromosome :", best_chromosome)
print("Best solution   : x =", best_x)
print("Minimum fitness : f(x) =", round(objective(best_x), 2))
print("Status          : Terminated")
print("Result          : Optimal solution obtained.")


