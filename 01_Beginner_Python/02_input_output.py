
# ==================================================
# Project: Python for Data Engineers
# File: 02_input_output.py
# Topic: Input and Output
# ==================================================

# PURPOSE:
# Programs often need to receive information from users
# and display processed results.
#
# input() collects information from the user.
# print() displays information on the screen.

# --------------------------------------------------
# 1. Collecting employee information
# --------------------------------------------------

# Names are stored as strings (str) because they contain text.
employee_name = input("Enter employee name: ")

# input() returns text by default.
# float() converts the salary into a decimal number
# so mathematical calculations can be performed.
monthly_salary = float(input("Enter monthly salary: "))

# int() converts working days into a whole number.
working_days = int(input("Enter working days: "))

# --------------------------------------------------
# 2. Displaying employee information
# --------------------------------------------------

print("\n--- Employee Information ---")

print("Employee Name:", employee_name)
print("Monthly Salary:", monthly_salary)
print("Working Days:", working_days)


# ==================================================
# PRACTICE CHALLENGES
# ==================================================

# Challenge 1:
# Ask the user to enter their department.

# Challenge 2:
# Ask the user to enter their employee ID.
# Store it as an integer.

# Challenge 3:
# Display all employee information together.

# Challenge 4:
# Calculate and display the employee's daily salary
# by dividing monthly salary by working days.
#
# Try solving these challenges independently!
