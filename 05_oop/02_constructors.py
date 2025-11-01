# 🧠 Topic: Constructors in Python
# A constructor is a special method __init__() that automatically runs when an object is created.

class Car:
    # Constructor initializes object attributes
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year

    def show_car(self):
        print(f"Car Brand: {self.brand}, Model: {self.model}, Year: {self.year}")


# Creating objects with different data
car1 = Car("Tesla", "Model X", 2024)
car2 = Car("BMW", "X5", 2023)

# Calling method
car1.show_car()
car2.show_car()

# Modifying object data
car1.year = 2025
car1.show_car()



# 📘 Explanation:

# __init__() → automatically called when an object is created

# You can pass parameters to initialize attributes

# Each object stores its own values in self.attribute

