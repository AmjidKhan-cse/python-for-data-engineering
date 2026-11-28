# Topic: List Comprehensions
# Purpose: Create and filter lists using concise Python syntax.
# Data Engineering connection: Useful for transforming and filtering
# records during data-cleaning and ETL processes.


# 1. Creating a new list using a for loop
numbers = [1, 2, 3, 4, 5]

squares = []

for number in numbers:
    squares.append(number ** 2)

print("Squares using loop:", squares)


# 2. The same operation using list comprehension
# Syntax: [expression for item in iterable]
squares = [number ** 2 for number in numbers]

print("Squares using comprehension:", squares)


# 3. Filtering values
# The if condition keeps only values greater than 10.
sales = [500, 1200, 800, 2000, 1500]

high_sales = [sale for sale in sales if sale > 1000]

print("High sales:", high_sales)


# 4. Transforming text data
# strip() removes extra spaces and lower() standardizes text.
names = [" ALI ", " AHMED ", " SARA "]

cleaned_names = [name.strip().lower() for name in names]

print("Cleaned names:", cleaned_names)


# 5. Filtering temperature records
temperatures = [20, 25, 30, 35, 40, 18]

hot_days = [temp for temp in temperatures if temp > 30]

print("Hot temperatures:", hot_days)


# 6. Conditional transformation
# If sales are above 1000, label them as High; otherwise Low.
sales_status = [
    "High" if sale > 1000 else "Low"
    for sale in sales
]

print("Sales status:", sales_status)


# 7. Working with strings
# Extract only names that begin with the letter A.
employees = ["Ali", "Ahmed", "Sara", "Amir", "John"]

a_names = [name for name in employees if name.startswith("A")]

print("Names starting with A:", a_names)


# PRACTICE CHALLENGES
# 1. Create a list of numbers from 1 to 10 using range().
# 2. Create a new list containing the squares of those numbers.
# 3. From marks = [45, 80, 67, 90, 32, 75],
#    create a list containing marks greater than 60.
# 4. Convert all names in a list to uppercase.
# 5. From temperatures = [15, 25, 35, 40, 20],
#    select temperatures greater than 30.
# 6. From sales = [500, 1500, 800, 2500],
#    create a list containing only sales above 1000.
