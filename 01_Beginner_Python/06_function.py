
# 06_functions.py
# Topic: Functions
# Purpose: Learn to create reusable blocks of code.
# Data Engineering connection: Functions help us clean, calculate,
# and process data without repeating code.


# 1. A simple function
# def is used to define a function.

def greet():
    print("Welcome to Data Engineering!")


# Calling the function runs its instructions.
greet()


# 2. Function with parameters
# Parameters allow us to give information to a function.

def calculate_total(price, quantity):
    total = price * quantity
    return total


# Arguments are the actual values passed to the function.
result = calculate_total(100, 5)
print("Total:", result)


# 3. Function with a default parameter
# A default value is used when no argument is provided.

def greet_student(name="Student"):
    print("Hello,", name)


greet_student("Amjid")
greet_student()


# 4. Function to process sales data
# This function calculates the average sales value.

def calculate_average(sales):
    total = sum(sales)
    number_of_records = len(sales)

    average = total / number_of_records
    return average


daily_sales = [1000, 1500, 2000, 2500]

average_sales = calculate_average(daily_sales)

print("Average daily sales:", average_sales)


# 5. Function to clean a text value
# strip() removes extra spaces from the beginning and end.
# lower() converts text into lowercase.

def clean_name(name):
    cleaned_name = name.strip().lower()
    return cleaned_name


customer_name = "  ALI KHAN  "

print("Cleaned name:", clean_name(customer_name))


# PRACTICE CHALLENGES
# 1. Create a function called square(number) that returns its square.
# 2. Create a function called multiply(a, b) that returns the product.
# 3. Create a function called calculate_total(sales) that returns
#    the sum of all values in a sales list.
# 4. Create a function called convert_to_upper(text) that returns
#    the text in uppercase.
# 5. Create a function called count_records(data) that returns
#    the number of records in a list.
