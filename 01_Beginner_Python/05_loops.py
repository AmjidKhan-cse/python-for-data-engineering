
# ==================================================
# Project: Python for Data Engineers
# File: 05_loops.py
# Topic: For Loops and While Loops
# ==================================================

# PURPOSE:
# Loops allow us to repeat operations automatically.
# Data Engineers use loops to process records,
# handle datasets, and perform repetitive tasks.


# --------------------------------------------------
# 1. FOR LOOP
# --------------------------------------------------

# Imagine we have daily sales records.
# A for loop processes each value one by one.

daily_sales = [1200, 1500, 1800, 2000]

for sale in daily_sales:
    print("Daily Sales:", sale)


# --------------------------------------------------
# 2. USING RANGE()
# --------------------------------------------------

# range() generates a sequence of numbers.
# Here, Python repeats the operation five times.

for number in range(1, 6):
    print("Processing Record:", number)


# --------------------------------------------------
# 3. CALCULATING TOTAL SALES USING A LOOP
# --------------------------------------------------

daily_sales = [1200, 1500, 1800, 2000]

total_sales = 0

# Add each sales value to the running total.
for sale in daily_sales:
    total_sales = total_sales + sale

print("Total Sales:", total_sales)


# --------------------------------------------------
# 4. WHILE LOOP
# --------------------------------------------------

# A while loop continues as long as its condition is True.
# Here, we simulate processing five records.

record_number = 1

while record_number <= 5:
    print("Processing Record:", record_number)

    # Increase the record number to avoid an infinite loop.
    record_number = record_number + 1


# --------------------------------------------------
# 5. FILTERING DATA USING A LOOP
# --------------------------------------------------

# Imagine we only want to identify sales above 1500.

sales = [500, 1200, 1800, 2200, 900]

for sale in sales:

    if sale > 1500:
        print("High Sales Record:", sale)


# ==================================================
# PRACTICE CHALLENGES
# ==================================================

# Challenge 1:
# Create a list containing five numbers.
# Use a for loop to print each number.

# Challenge 2:
# Create a list of sales:
# [1000, 2000, 3000, 4000]
# Use a loop to calculate total sales.

# Challenge 3:
# Use range() to print numbers from 1 to 10.

# Challenge 4:
# Create a list of temperatures:
# [20, 35, 28, 40, 18]
# Use a loop to print temperatures greater than 30.

# Challenge 5:
# Use a while loop to print numbers from 1 to 5.

# Challenge 6:
# Count how many records are present in this list:
# records = ["A", "B", "C", "D", "E"]
# Use a loop and a counter variable.

# Try solving these challenges independently!
