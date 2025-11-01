# 🧠 Topic: Classes and Objects in Python
# A class is a blueprint for creating objects. Objects are instances of a class that contain attributes (data) and methods (functions).

# Defining a class
class Student:
    # Class attribute (shared by all objects)
    college_name = "Parul University"

    # Constructor (special method called automatically when an object is created)
    def __init__(self, name, roll):
        self.name = name      # Instance variable unique to each object
        self.roll = roll

    # Instance method
    def show_details(self):
        print(f"Name: {self.name}, Roll: {self.roll}, College: {Student.college_name}")


# Creating objects (instances of the class)
student1 = Student("Aditya", 101)
student2 = Student("Raj", 102)

# Accessing instance attributes
print(student1.name)   # Output: Aditya
print(student2.roll)   # Output: 102

# Calling instance method
student1.show_details()
student2.show_details()



# 📘 Explanation:

# __init__() → automatically called when an object is created

# You can pass parameters to initialize attributes

# Each object stores its own values in self.attribute

