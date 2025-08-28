# Assignment 1: Design Your Own Class! 🏗️

# Parent class
class Smartphone:
    def __init__(self, brand, model, battery):
        self.brand = brand
        self.model = model
        self.battery = battery  # percentage
    
    def call(self, number):
        print(f"{self.brand} {self.model} is calling {number}... 📞")
    
    def charge(self):
        self.battery = 100
        print(f"{self.brand} {self.model} is now fully charged 🔋")

# Child class inheriting from Smartphone
class Smartwatch(Smartphone):
    def __init__(self, brand, model, battery, strap_color):
        # call the parent constructor
        super().__init__(brand, model, battery)
        self.strap_color = strap_color
    
    def heart_rate(self):
        print(f"{self.brand} {self.model} is measuring heart rate ❤️")

# Create objects
phone1 = Smartphone("Apple", "iPhone 15", 75)
watch1 = Smartwatch("Samsung", "Galaxy Watch 6", 50, "Black")

# Using methods
phone1.call("251-456-789")
phone1.charge()
watch1.heart_rate()
watch1.charge()


# Assignment 2: Polymorphism Challenge! 🎭

class Vehicle:
    def move(self):
        print("This vehicle moves in some way...")

class Car(Vehicle):
    def move(self):
        print("Driving 🚗")

class Plane(Vehicle):
    def move(self):
        print("Flying ✈️")

class Boat(Vehicle):
    def move(self):
        print("Sailing 🚤")

# Create list of vehicles
vehicles = [Car(), Plane(), Boat()]

# Demonstrate polymorphism
for v in vehicles:
    v.move()
