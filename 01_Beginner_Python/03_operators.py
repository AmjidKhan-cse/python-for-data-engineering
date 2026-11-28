
# ==================================================
# Project: Python for Data Engineers
# File: 03_operators.py
# Topic: Python Operators
# ==================================================

# PURPOSE:
# Operators perform calculations and comparisons.
# They are useful when processing and analysing data.


# --------------------------------------------------
# 1. Arithmetic Operators
# --------------------------------------------------

# Imagine we are processing sales records.

sales_day_1 = 1200
sales_day_2 = 1500

# Addition: Calculate total sales.
total_sales = sales_day_1 + sales_day_2

# Subtraction: Calculate the difference in sales.
sales_difference = sales_day_2 - sales_day_1

# Multiplication: Calculate total revenue.
price_per_item = 50
items_sold = 100

total_revenue = price_per_item * items_sold

# Division: Calculate average sales.
average_sales = total_sales / 2

print("--- Arithmetic Operations ---")
print("Total Sales:", total_sales)
print("Sales Difference:", sales_difference)
print("Total Revenue:", total_revenue)
print("Average Sales:", average_sales)


# --------------------------------------------------
# 2. Comparison Operators
# --------------------------------------------------

# Comparison operators compare two values.
# They return Boolean results: True or False.

sales_target = 2000

target_achieved = total_sales >= sales_target

print("\n--- Comparison Operations ---")
print("Target Achieved:", target_achieved)
print("Sales Equal to Target:", total_sales == sales_target)
print("Sales Below Target:", total_sales < sales_target)


# --------------------------------------------------
# 3. Logical Operators
# --------------------------------------------------

# Logical operators combine multiple conditions.

daily_records = 500
minimum_records = 100

# Both conditions must be True when using AND.
data_is_valid = daily_records >= minimum_records and total_sales > 0

# At least one condition must be True when using OR.
needs_review = total_sales < 1000 or daily_records < 100

print("\n--- Logical Operations ---")
print("Data Is Valid:", data_is_valid)
print("Needs Review:", needs_review)


# ==================================================
# PRACTICE CHALLENGES
# ==================================================

# Challenge 1:
# Create two variables containing different sales amounts.
# Calculate and print their total.

# Challenge 2:
# Create a variable called product_price.
# Create another variable called quantity.
# Calculate the total product cost using multiplication.

# Challenge 3:
# Compare total_sales with 3000.
# Print whether sales are greater than 3000.

# Challenge 4:
# Create two conditions:
# - total_sales is greater than 1000.
# - daily_records is greater than 200.
# Use AND to check whether both conditions are True.

# Challenge 5:
# Calculate the remainder when 25 is divided by 4.
# Hint: Use the modulus operator (%).

# Try solving these challenges independently!
