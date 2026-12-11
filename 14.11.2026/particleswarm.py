
import random

def fitness(x):
    return -x**2 + 5*x + 20

n = 20
iterations = 100

w = 0.7
c1 = 1.5
c2 = 1.5

particles = [random.uniform(-10, 10) for _ in range(n)]
velocity = [0 for _ in range(n)]

pbest = particles.copy()
gbest = max(pbest, key=fitness)

for _ in range(iterations):

    for i in range(n):

        r1 = random.random()
        r2 = random.random()

        velocity[i] = (w * velocity[i]
                       + c1 * r1 * (pbest[i] - particles[i])
                       + c2 * r2 * (gbest - particles[i]))

        particles[i] += velocity[i]

        particles[i] = max(-10, min(10, particles[i]))

        if fitness(particles[i]) > fitness(pbest[i]):
            pbest[i] = particles[i]

    gbest = max(pbest, key=fitness)

print("Somagutta Rakshitha Reddy_1BF24CS296")

print("Best Position :", gbest)
print("Maximum Value :", fitness(gbest))
