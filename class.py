# Base class
class Device:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
    
    def device_info(self):
        return f"{self.brand} {self.model}"

# Child class with encapsulation
class Smartphone(Device):
    def __init__(self, brand, model, storage, battery):
        super().__init__(brand, model)   # Inheritance
        self.__storage = storage        # Encapsulation (private attribute)
        self.battery = battery
    
    def charge(self, amount):
        self.battery = min(100, self.battery + amount)
        print(f"🔋 Battery charged to {self.battery}%")
    
    def use_storage(self, space):
        if space <= self.__storage:
            self.__storage -= space
            print(f"📱 Used {space}GB. Remaining: {self.__storage}GB")
        else:
            print("⚠️ Not enough storage!")
    
    def get_storage(self):
        return self.__storage

# Creating objects
phone1 = Smartphone("Apple", "iPhone 15", 256, 80)
phone2 = Smartphone("Samsung", "Galaxy S24", 128, 50)

print(phone1.device_info())   # Apple iPhone 15
phone1.charge(15)             # Battery charged to 95%
phone1.use_storage(50)        # Used 50GB



#polimophism challenge

class Animal:
    def move(self):
        raise NotImplementedError("Subclasses must implement this method")

class Dog(Animal):
    def move(self):
        print("🐕 Running on four legs!")

class Bird(Animal):
    def move(self):
        print("🐦 Flying in the sky!")

class Fish(Animal):
    def move(self):
        print("🐟 Swimming in the water!")

# Polymorphism in action
animals = [Dog(), Bird(), Fish()]

for animal in animals:
    animal.move()

