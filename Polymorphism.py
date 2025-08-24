class Animal:
    def move(self):
        print("This animal moves in some way.")

class Dog(Animal):
    def move(self):
        print("The dog runs 🐕")

class Bird(Animal):
    def move(self):
        print("The bird flies 🕊️")

class Fish(Animal):
    def move(self):
        print("The fish swims 🐠")

# Vehicles
class Vehicle:
    def move(self):
        print("This vehicle moves somehow.")

class Car(Vehicle):
    def move(self):
        print("The car drives 🚗")

class Plane(Vehicle):
    def move(self):
        print("The plane flies ✈️")

class Boat(Vehicle):
    def move(self):
        print("The boat sails 🚤")

# Polymorphism in action
animals = [Dog(), Bird(), Fish()]
vehicles = [Car(), Plane(), Boat()]

print("\n--- Animals in action ---")
for a in animals:
    a.move()

print("\n--- Vehicles in action ---")
for v in vehicles:
    v.move()
