import random
random.seed(2345)

# Initial population (5-bit chromosomes)
population = [12, 25, 1, 19]

POP_SIZE = 4
CHROMOSOME_LENGTH = 5
MAX_GENERATIONS = 4
# Fitness function
def fitness(x):
    return x * x
# Convert decimal to binary
def binary(x):
    return format(x, '05b')
# Roulette Wheel Selection
def selection(population):
    fitness_values = [fitness(x) for x in population]
    return random.choices(
        population,
        weights=fitness_values,
        k=POP_SIZE
    )
# Crossover
def crossover(parents):
    offspring = []
    for i in range(0, POP_SIZE, 2):
        p1 = binary(parents[i])
        p2 = binary(parents[i + 1])
        # Random crossover point
        point = random.randint(1, 4)
        child1 = p1[:point] + p2[point:]
        child2 = p2[:point] + p1[point:]
        offspring.append(int(child1, 2))
        offspring.append(int(child2, 2))
    return offspring
# Mutation
def mutation(offspring):
    for i in range(len(offspring)):
        # Randomly select a bit position
        bit = random.randint(0, 4)
        # Flip the selected bit
        offspring[i] = offspring[i] ^ (1 << (4 - bit))
    return offspring

print("SOMAGUTTA RAKSHITHA REDDY_1BF24CS296")
print("Maximize f(x) = x^2")

for generation in range(MAX_GENERATIONS):
    # Step 1: Fitness calculation
    fitness_values = [fitness(x) for x in population]
    total_fitness = sum(fitness_values)
    average_fitness = total_fitness / POP_SIZE
    # Step 2: Calculate probability
    probabilities = [
        f / total_fitness for f in fitness_values
    ]
    # Step 3: Expected count
    expected_counts = [
        f / average_fitness for f in fitness_values
    ]
    # Step 4: Selection
    parents = selection(population)
    # Step 5: Crossover
    offspring = crossover(parents)
    # Step 6: Mutation
    new_population = mutation(offspring)
    # Step 7: Replace old population
    population = new_population
    # Find best chromosome
    best = max(population, key=fitness)
    print(
        f"Gen {generation}: Best x = {best} | "
        f"Fitness (x^2) = {fitness(best)} | "
        f"Chrom = {list(map(int, binary(best)))}"
    )

