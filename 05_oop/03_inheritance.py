# 🧠 Topic: Inheritance in Python
# Inheritance allows one class (child) to use the properties and methods of another class (parent).

# Parent class
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def show_info(self):
        print(f"Name: {self.name}, Age: {self.age}")


# Child class inheriting from Person
class Student(Person):
    def __init__(self, name, age, roll):
        # Call parent class constructor
        super().__init__(name, age)
        self.roll = roll

    def show_student(self):
        print(f"Student Roll No: {self.roll}")


# Creating object of child class
s1 = Student("Aditya", 21, 101)
s1.show_info()       # From parent class
s1.show_student()    # From child class


# 📘 Explanation:

# super().__init__() → calls the parent class constructor

# Child inherits parent’s data and methods

# You can add new attributes/methods in the child class