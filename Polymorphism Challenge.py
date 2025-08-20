class Car:
    def move(self):
        print("🚗 Driving on the road")

class Plane:
    def move(self):
        print("✈️ Flying in the sky")

class Boat:
    def move(self):
        print("⛵ Sailing on the water")

# List of different objects
vehicles = [Car(), Plane(), Boat()]

# Polymorphism: same method name, different behaviors
for v in vehicles:
    v.move()
