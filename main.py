import random
import matplotlib.pyplot as plt

class Organism:
    def __init__(self, name, species, energy, reproduction_rate):
        self.name = name
        self.species = species
        self.energy = energy
        self.reproduction_rate = reproduction_rate

    def eat(self, food_energy):
        self.energy += food_energy

    def reproduce(self):
        if self.energy >= 20 and random.random() < self.reproduction_rate:
            self.energy -= 10
            return Organism(f"{self.species}_{random.randint(100, 999)}", self.species, 5, self.reproduction_rate)
        return None

    def __str__(self):
        return f"{self.name} ({self.species}): Energy = {self.energy}"

class Plant(Organism):
    def __init__(self, name, species, energy, sunlight_absorption):
        super().__init__(name, species, energy, 0.05)  # Plants reproduce slowly
        self.sunlight_absorption = sunlight_absorption

    def photosynthesize(self):
        self.energy += self.sunlight_absorption

class Animal(Organism):
    def __init__(self, name, species, energy, food_type, hunting_skill, reproduction_rate):
        super().__init__(name, species, energy, reproduction_rate)
        self.food_type = food_type
        self.hunting_skill = hunting_skill

    def hunt(self, prey):
        if prey.species == self.food_type and random.random() < self.hunting_skill:
            food_energy = prey.energy
            prey.energy = 0  # Prey is consumed
            self.eat(food_energy)
            return True
        return False

class Ecosystem:
    def __init__(self, name, size, initial_plants, initial_animals):
        self.name = name
        self.size = size
        self.plants = initial_plants
        self.animals = initial_animals
        self.organisms = self.plants + self.animals
        self.time = 0

    def simulate_step(self):
        self.time += 1

        # Plant actions
        for plant in self.plants:
            plant.photosynthesize()
            new_plant = plant.reproduce()
            if new_plant:
                self.plants.append(new_plant)
                self.organisms.append(new_plant)

        # Animal actions
        for animal in self.animals:
            # Hunting
            prey = random.choice(self.plants + self.animals) if (self.plants + self.animals) else None #Prevent error if no organisms exist
            if prey and prey != animal:
                if animal.hunt(prey):
                    if prey in self.plants:
                        self.plants.remove(prey)
                    elif prey in self.animals:
                        self.animals.remove(prey)
                    self.organisms.remove(prey)

            # Reproduction
            new_animal = animal.reproduce()
            if new_animal:
                self.animals.append(new_animal)
                self.organisms.append(new_animal)

        # Energy loss for all organisms
        for organism in self.organisms:
            organism.energy -= 1
            if organism.energy <= 0:
                if organism in self.plants:
                    self.plants.remove(organism)
                if organism in self.animals:
                    self.animals.remove(organism)
                self.organisms.remove(organism)

    def display_state(self):
        print(f"\n--- Ecosystem: {self.name} (Time: {self.time}) ---")
        print(f"Total Organisms: {len(self.organisms)}")
        print(f"Plants: {len(self.plants)}")
        print(f"Animals: {len(self.animals)}")
        for organism in self.organisms:
            print(organism)

    def plot_population(self, plant_counts, animal_counts):
        plt.plot(plant_counts, label="Plants")
        plt.plot(animal_counts, label="Animals")
        plt.xlabel("Time Step")
        plt.ylabel("Population Size")
        plt.title("Ecosystem Population Dynamics")
        plt.legend()
        plt.show()

# Simulation setup
initial_plants = [Plant("Grass_1", "Grass", 10, 2), Plant("Tree_1", "Tree", 15, 1)]
initial_animals = [Animal("Rabbit_1", "Rabbit", 8, "Grass", 0.6, 0.2), Animal("Fox_1", "Fox", 12, "Rabbit", 0.8, 0.1)]

ecosystem = Ecosystem("Forest", 100, initial_plants, initial_animals)

# Simulation loop
num_steps = 20
plant_counts = []
animal_counts = []

for _ in range(num_steps):
    ecosystem.simulate_step()
    ecosystem.display_state()
    plant_counts.append(len(ecosystem.plants))
    animal_counts.append(len(ecosystem.animals))

ecosystem.plot_population(plant_counts, animal_counts)