
# ==================================================
# Project: Python for Data Engineers
# File: 04_conditional_statements.py
# Topic: Conditional Statements
# ==================================================

# PURPOSE:
# Conditional statements allow programs to make decisions.
# In Data Engineering, they help validate records,
# classify data, and identify incorrect values.


# --------------------------------------------------
# 1. Using IF and ELSE
# --------------------------------------------------

# Imagine we are checking a sales record.

sales_amount = 1500

# Check whether the sales amount is positive.
if sales_amount > 0:
    print("Valid sales record")

else:
    print("Invalid sales record")


# --------------------------------------------------
# 2. Using IF, ELIF and ELSE
# --------------------------------------------------

# Classify sales based on their amount.

if sales_amount > 1000:
    print("High Sales")

elif sales_amount >= 500:
    print("Medium Sales")

else:
    print("Low Sales")


# --------------------------------------------------
# 3. Checking Data Quality
# --------------------------------------------------

# Data engineers must check records before processing them.

record_count = 250
minimum_records = 100

if record_count >= minimum_records:
    print("Dataset passed validation")

else:
    print("Dataset requires review")


# --------------------------------------------------
# 4. Using Multiple Conditions
# --------------------------------------------------

# AND requires both conditions to be True.

sales_target = 2000

if sales_amount > 0 and sales_amount < sales_target:
    print("Sales are below the target")

else:
    print("Sales are zero, negative, or have reached the target")


# ==================================================
# PRACTICE CHALLENGES
# ==================================================

# Challenge 1:
# Create a variable called temperature.
# If temperature is greater than 30, print "Hot Weather".
# Otherwise, print "Normal Weather".

# Challenge 2:
# Create a variable called marks.
# If marks are 80 or above, print "A Grade".
# If marks are 60 or above, print "B Grade".
# Otherwise, print "Needs Improvement".

# Challenge 3:
# Create a variable called data_size.
# If data_size is greater than 1000, print "Large Dataset".
# Otherwise, print "Small Dataset".

# Challenge 4:
# Create two variables:
# records_processed = 500
# records_received = 500
#
# Use IF and ELSE to check whether all received
# records have been processed.

# Challenge 5:
# Create a variable called salary.
# Check whether salary is between 20000 and 50000.
# Use AND to check both conditions.

# Try solving these challenges independently!
