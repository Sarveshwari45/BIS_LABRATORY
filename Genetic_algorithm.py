#genetic_algorithm_applications
#APPLICATION-TIMETABLE SCHEDULING OPTIMIZATION USING GENETIC ALGORITHM
import random

n = int(input("Enter number of subjects: "))

subjects = []

for i in range(n):
    s = input("Enter subject name: ")
    subjects.append(s)

slots = list(range(1, n + 1))

population_size = 10
mutation_rate = 0.1
generations = 50

def fitness(individual):
    conflicts = len(individual) - len(set(individual))
    return 1 / (1 + conflicts)

population = []

for i in range(population_size):
    population.append(random.sample(slots, n))

for gen in range(generations):

    population.sort(key=fitness, reverse=True)

    new_population = population[:2]

    while len(new_population) < population_size:

        parent1 = random.choice(population[:5])
        parent2 = random.choice(population[:5])

        point = random.randint(1, n - 1)

        child = parent1[:point] + parent2[point:]

        if random.random() < mutation_rate:
            a, b = random.sample(range(n), 2)
            child[a], child[b] = child[b], child[a]

        new_population.append(child)

    population = new_population

best = max(population, key=fitness)

print("\nOptimized Timetable:")

for i in range(n):
    print(subjects[i], "-> Slot", best[i])

print("Fitness Value:", fitness(best))
