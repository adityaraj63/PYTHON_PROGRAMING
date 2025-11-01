# 🧠 Topic: Abstraction in Python
# Abstraction hides internal implementation and exposes only necessary details.

from abc import ABC, abstractmethod  # Import abstract base class module

# Abstract class (blueprint for subclasses)
class Vehicle(ABC):
    @abstractmethod
    def start(self):
        pass

    @abstractmethod
    def stop(self):
        pass


# Concrete class implementing abstract methods
class Car(Vehicle):
    def start(self):
        print("Car started 🚗")

    def stop(self):
        print("Car stopped 🛑")


class Bike(Vehicle):
    def start(self):
        print("Bike started 🚲")

    def stop(self):
        print("Bike stopped ❌")


# Creating objects of concrete classes
c1 = Car()
c1.start()
c1.stop()

b1 = Bike()
b1.start()
b1.stop()


# 📘 Explanation:

# ABC → used to create abstract classes.

# @abstractmethod → must be implemented by subclasses.

# Abstract class cannot be instantiated.

# Helps in defining rules and blueprints for other classes.