  #gene_expression_application
#APPLICATION-ELECTRICITY CONSUMPTION OPTIMIZATION
import random

random.seed(10)

# Step 1: Define electrical appliances
appliances = ["AC", "Washing Machine", "Refrigerator", "TV"]

# Power consumption in kW
power = [1.5, 0.5, 0.2, 0.1]

# Required operating hours
required_hours = [6, 2, 24, 5]

# Step 2: Initialize parameters
population_size = 20
generations = 100
mutation_rate = 0.1
crossover_rate = 0.8

electricity_rate = 8  # Cost per kWh

# Step 3: Initialize population
population = [
    [random.randint(1, 24) for _ in appliances]
    for _ in range(population_size)
]

# Step 4: Calculate fitness
def fitness(chromosome):

    total_cost = 0
    penalty = 0

    for i in range(len(appliances)):

        energy = power[i] * chromosome[i]
        total_cost += energy * electricity_rate

        if chromosome[i] < required_hours[i]:
            penalty += (required_hours[i] -
                        chromosome[i]) * 100

    return -(total_cost + penalty)

# Step 5: Evolution process
for generation in range(generations):

    population.sort(key=fitness, reverse=True)

    # Selection
    new_population = population[:2]

    while len(new_population) < population_size:

        parent1 = random.choice(population[:10])
        parent2 = random.choice(population[:10])

        child = parent1.copy()

        # Crossover
        if random.random() < crossover_rate:
            point = random.randint(1, 3)
            child = parent1[:point] + parent2[point:]

        # Mutation
        for i in range(len(child)):
            if random.random() < mutation_rate:
                child[i] = random.randint(1, 24)

        new_population.append(child)

    population = new_population

# Step 6: Find best solution
best_solution = max(population, key=fitness)

# Step 7: Gene Expression
total_energy = 0
total_cost = 0

print("Optimized Electricity Schedule")

for i in range(len(appliances)):

    hours = best_solution[i]
    energy = power[i] * hours
    cost = energy * electricity_rate

    total_energy += energy
    total_cost += cost

    print(appliances[i], ":", hours, "hours")

print("\nTotal Energy Consumption:",
      round(total_energy, 2), "kWh")

print("Total Electricity Cost: Rs.",
      round(total_cost, 2))

print("Fitness Value:", fitness(best_solution))
