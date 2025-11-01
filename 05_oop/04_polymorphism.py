# 🧠 Topic: Polymorphism in Python
# Polymorphism means "many forms" — same method name can behave differently depending on the object.

# Example 1️⃣: Method Overriding
class Animal:
    def sound(self):
        print("Animals make sound")

class Dog(Animal):
    def sound(self):
        print("Dog barks 🐶")

class Cat(Animal):
    def sound(self):
        print("Cat meows 🐱")

# Different classes, same method name
animals = [Dog(), Cat(), Animal()]
for a in animals:
    a.sound()  # Each class has its own version of 'sound()'


# Example 2️⃣: Duck Typing
class Laptop:
    def code(self):
        print("Coding on a laptop 💻")

class Mobile:
    def code(self):
        print("Coding on a mobile 📱")

# Function that works for any object with 'code' method
def coder(device):
    device.code()

coder(Laptop())
coder(Mobile())


# 📘 Explanation:

# Method Overriding: Child class changes a method from parent class.

# Duck Typing: If an object has the same method name, Python doesn’t care about its type — just calls it.