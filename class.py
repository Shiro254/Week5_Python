# Parent class
class Device:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def info(self):
        return f"{self.brand} {self.model}"

# Child class (inherits from Device)
class Smartphone(Device):
    def __init__(self, brand, model, os, battery_life):
        super().__init__(brand, model)  # call parent constructor
        self.os = os
        self.battery_life = battery_life

    def call(self, contact):
        return f"Calling {contact} using {self.brand} {self.model}..."

    def charge(self):
        return f"{self.model} is charging. Battery: {self.battery_life}%"

# Create objects
phone1 = Smartphone("Apple", "iPhone 15", "iOS", 90)
phone2 = Smartphone("Samsung", "Galaxy S24", "Android", 80)

# Test methods
print(phone1.info())
print(phone1.call("Alice"))
print(phone2.charge())
class Vehicle:
    def move(self):
        pass  # empty method to be overridden

class Car(Vehicle):
    def move(self):
        return "Driving 🚗"

class Plane(Vehicle):
    def move(self):
        return "Flying ✈️"

class Boat(Vehicle):
    def move(self):
        return "Sailing 🚤"

# Polymorphism in action
vehicles = [Car(), Plane(), Boat()]

for v in vehicles:
    print(v.move())
