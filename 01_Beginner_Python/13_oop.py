# 13_oop.py
# Topic: Object-Oriented Programming (OOP)
# Purpose: Organize code using classes and objects.
# Data Engineering connection: Classes can represent customers,
# database records, and data-processing systems.


# 1. Creating a class
# A class is a blueprint for creating objects.

class Student:

    # __init__ runs automatically when an object is created.
    # self refers to the current object.
    def __init__(self, name, age, marks):
        self.name = name
        self.age = age
        self.marks = marks

    # A method is a function defined inside a class.
    def display_info(self):
        print("Name:", self.name)
        print("Age:", self.age)
        print("Marks:", self.marks)


# 2. Creating objects
# Each object has its own data.

student1 = Student("Ali", 21, 85)
student2 = Student("Ahmed", 22, 90)

student1.display_info()
student2.display_info()


# 3. Accessing and updating object attributes
print("Original marks:", student1.marks)

student1.marks = 95

print("Updated marks:", student1.marks)


# 4. Creating a class for sales records
# A class can organize related data and calculations.

class SalesRecord:

    def __init__(self, product, quantity, price):
        self.product = product
        self.quantity = quantity
        self.price = price

    def calculate_total(self):
        return self.quantity * self.price

    def display_record(self):
        print("Product:", self.product)
        print("Quantity:", self.quantity)
        print("Price:", self.price)
        print("Total:", self.calculate_total())


# Creating a sales record object.
record1 = SalesRecord("Laptop", 3, 80000)

record1.display_record()


# 5. Inheritance
# A child class can reuse attributes and methods from a parent class.

class Employee:

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def display_employee(self):
        print("Employee:", self.name)
        print("Salary:", self.salary)


class DataEngineer(Employee):

    def process_data(self):
        print(self.name, "is processing data.")


# DataEngineer inherits from Employee.
engineer1 = DataEngineer("Ali", 70000)

engineer1.display_employee()
engineer1.process_data()


# PRACTICE CHALLENGES
# 1. Create a class called Car with brand and model attributes.
# 2. Create two Car objects with different information.
# 3. Create a method called display_info() inside the Car class.
# 4. Create a class called Employee with name and salary.
# 5. Add a method that calculates an employee's annual salary.
# 6. Create a class called Customer with customer_id and name.
# 7. Create a child class called PremiumCustomer that inherits Customer.
