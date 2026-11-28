
# 08_tuples.py
# Topic: Tuples
# Purpose: Store multiple values in an ordered, unchangeable collection.
# Data Engineering connection: Tuples can represent fixed records
# and values returned from database queries.


# 1. Creating a tuple
# Parentheses are commonly used to create tuples.
student = ("Ali", 21, 3.5)

print("Student record:", student)


# 2. Accessing tuple elements
# Like lists, tuple indexing starts from zero.
print("Name:", student[0])
print("Age:", student[1])
print("GPA:", student[2])


# 3. Tuple with different data types
# A tuple can store strings, integers, and floating-point values.
employee = ("Ahmed", 50000, "Data Analyst")

print("Employee:", employee)


# 4. Tuple length
# len() tells us how many elements are stored.
print("Number of student fields:", len(student))


# 5. Counting values
# count() counts how many times a value appears.
numbers = (10, 20, 10, 30, 10, 40)

print("Number of times 10 appears:", numbers.count(10))


# 6. Finding the position of a value
# index() returns the position of the first matching value.
print("Position of 30:", numbers.index(30))


# 7. Looping through a tuple
# We can process tuple records using a for loop.
for value in student:
    print("Student detail:", value)


# 8. Tuple unpacking
# Unpacking assigns tuple elements to separate variables.
name, age, gpa = student

print("Student name:", name)
print("Student age:", age)
print("Student GPA:", gpa)


# 9. Converting a tuple into a list
# Convert to a list when you need to modify the values.
student_list = list(student)

student_list[0] = "Amjid"

print("Modified student record:", student_list)


# PRACTICE CHALLENGES
# 1. Create a tuple containing five city names.
# 2. Print the first and last city.
# 3. Count how many times a number appears in a tuple.
# 4. Find the position of a particular value using index().
# 5. Create a tuple containing a student's name, age, and marks.
# 6. Unpack the tuple into three separate variables.
