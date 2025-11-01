# 🧠 Topic: Encapsulation in Python
# Encapsulation means binding data and methods together and restricting direct access to data.

class BankAccount:
    def __init__(self, name, balance):
        self.name = name
        self.__balance = balance   # private variable

    # Getter method
    def get_balance(self):
        return self.__balance

    # Setter method
    def set_balance(self, amount):
        if amount < 0:
            print("❌ Invalid amount")
        else:
            self.__balance = amount
            print("✅ Balance updated successfully")

    def show_info(self):
        print(f"Account Holder: {self.name}, Balance: ₹{self.__balance}")


acc1 = BankAccount("Aditya", 10000)
acc1.show_info()

# Accessing private variable (❌ Not allowed directly)
# print(acc1.__balance)  # Error

# ✅ Using getter and setter
print("Balance:", acc1.get_balance())
acc1.set_balance(15000)
acc1.show_info()

# ❌ Invalid update
acc1.set_balance(-2000)


# 📘 Explanation:

# Private variables (__var) cannot be accessed directly outside class.

# Use getter and setter methods to safely read/write data.

# Helps in data protection and security.