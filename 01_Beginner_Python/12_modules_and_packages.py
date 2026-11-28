# 12_modules_and_packages.py
# Topic: Modules and Packages
# Purpose: Learn how to reuse code written in other Python files.
# Data Engineering connection: Python libraries provide tools for
# working with dates, files, calculations, databases, and datasets.


# 1. Importing a complete module
# math is a built-in Python module for mathematical operations.

import math

number = 144

square_root = math.sqrt(number)

print("Square root:", square_root)


# 2. Importing a module with an alias
# An alias gives a module a shorter name.
# datetime is useful when working with dates and times.

import datetime as dt

today = dt.date.today()

print("Today's date:", today)


# 3. Importing a specific function
# We can import only the function we need.

from math import factorial

result = factorial(5)

print("Factorial:", result)


# 4. Using the random module
# random can generate random values.
# This is useful for creating sample data during testing.

import random

sample_sales = random.randint(1000, 5000)

print("Sample sales:", sample_sales)


# 5. Creating reusable functions
# Functions can be stored in separate Python files
# and imported into other files.

def calculate_total(sales):
    return sum(sales)


daily_sales = [1000, 1500, 2000]

total = calculate_total(daily_sales)

print("Total sales:", total)


# 6. Understanding module information
# __name__ tells us how a Python file is being used.
# When a file runs directly, __name__ becomes "__main__".

if __name__ == "__main__":
    print("This file is running directly.")


# PRACTICE CHALLENGES
# 1. Import the math module and calculate the square root of 225.
# 2. Import the datetime module and print today's date.
# 3. Import factorial from math and calculate factorial of 6.
# 4. Use random.randint() to generate a number between 1 and 100.
# 5. Create a function that calculates the average of a sales list.
# 6. Explain the difference between a module and a package.
