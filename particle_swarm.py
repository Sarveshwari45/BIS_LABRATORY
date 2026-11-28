
# particle_swarm_application
#APPLICATION-FIND THE BEST DELIVERY DISTANCE BY OPTIMIZING THE ROUTE COORDINATES
import random

def fitness(x, y):
    return (x - 3)**2 + (y - 4)**2

n = int(input("Enter number of particles: "))

iterations = 50
w = 0.5
c1 = 1.5
c2 = 1.5

particles = [[random.uniform(-10, 10),
              random.uniform(-10, 10)] for i in range(n)]

velocities = [[random.uniform(-1, 1),
               random.uniform(-1, 1)] for i in range(n)]

pbest = [p.copy() for p in particles]

gbest = min(pbest, key=lambda p: fitness(p[0], p[1])).copy()

print("\n========== PARTICLE SWARM OPTIMIZATION ==========")

print("\nAlgorithm Parameters:")
print("Number of Particles:", n)
print("Number of Iterations:", iterations)
print("Inertia Weight:", w)
print("Cognitive Coefficient:", c1)
print("Social Coefficient:", c2)

print("\n========== INITIAL PARTICLE POSITIONS ==========")

for j in range(n):
    print("Particle", j+1,
          ": X =", round(particles[j][0], 4),
          ", Y =", round(particles[j][1], 4),
          ", Fitness =", round(fitness(particles[j][0], particles[j][1]), 4))

print("\nInitial Global Best:")
print("X =", round(gbest[0], 4))
print("Y =", round(gbest[1], 4))
print("Fitness =", round(fitness(gbest[0], gbest[1]), 4))

print("\n========== OPTIMIZATION PROCESS ==========")

for i in range(iterations):

    for j in range(n):

        for k in range(2):

            r1 = random.random()
            r2 = random.random()

            velocities[j][k] = (
                w * velocities[j][k]
                + c1 * r1 * (pbest[j][k] - particles[j][k])
                + c2 * r2 * (gbest[k] - particles[j][k])
            )

            particles[j][k] += velocities[j][k]

        if fitness(particles[j][0], particles[j][1]) < fitness(pbest[j][0], pbest[j][1]):
            pbest[j] = particles[j].copy()

    gbest = min(pbest, key=lambda p: fitness(p[0], p[1])).copy()

    if i in [0, 9, 19, 29, 39, 49]:
        print("\nIteration:", i + 1)
        print("Best X:", round(gbest[0], 4))
        print("Best Y:", round(gbest[1], 4))
        print("Best Fitness:", round(fitness(gbest[0], gbest[1]), 4))

print("\n========== FINAL BEST SOLUTION ==========")

print("Optimal X Value:", round(gbest[0], 4))
print("Optimal Y Value:", round(gbest[1], 4))
print("Minimum Fitness:", round(fitness(gbest[0], gbest[1]), 4))

print("\nOptimization Status: Successful")
print("Algorithm: Particle Swarm Optimization")
print("Total Particles:", n)
print("Total Iterations:", iterations)

print("==============================================")
