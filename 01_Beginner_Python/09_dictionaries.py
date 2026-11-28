# Topic: Dictionaries
# Purpose: Store data using key-value pairs.
# Data Engineering connection: JSON and API records commonly
# use key-value structures similar to Python dictionaries.


# 1. Creating a dictionary
student = {
    "name": "Ali",
    "age": 21,
    "marks": 85,
    "department": "Computer Systems Engineering"
}

print("Student record:", student)


# 2. Accessing values using keys
# Keys help us retrieve specific pieces of information.
print("Name:", student["name"])
print("Marks:", student["marks"])


# 3. Using get()
# get() safely retrieves a value.
# It returns None if the key does not exist.
print("Age:", student.get("age"))
print("Email:", student.get("email"))


# 4. Adding a new key-value pair
student["email"] = "ali@example.com"

print("Updated student:", student)


# 5. Updating an existing value
student["marks"] = 90

print("Updated marks:", student["marks"])


# 6. Removing a key-value pair
# pop() removes a key and returns its value.
student.pop("email")

print("After removing email:", student)


# 7. Getting all keys and values
print("Keys:", student.keys())
print("Values:", student.values())


# 8. Looping through a dictionary
# items() gives us both the key and its value.
for key, value in student.items():
    print(key, ":", value)


# 9. Nested dictionaries
# A dictionary can contain other dictionaries.
students = {
    "student1": {
        "name": "Ali",
        "marks": 85
    },
    "student2": {
        "name": "Ahmed",
        "marks": 92
    }
}

print("Second student:", students["student2"]["name"])
print("Second student's marks:", students["student2"]["marks"])


# 10. Processing dictionary records
sales_record = {
    "product": "Laptop",
    "quantity": 5,
    "price": 80000
}

total_sales = sales_record["quantity"] * sales_record["price"]

print("Product:", sales_record["product"])
print("Total sales:", total_sales)


# PRACTICE CHALLENGES
# 1. Create an employee dictionary with name, age, and salary.
# 2. Print the employee's name and salary.
# 3. Add a new key called "department".
# 4. Update the employee's salary.
# 5. Loop through the dictionary and print every key and value.
# 6. Create a nested dictionary containing two students and their marks.
# 7. Calculate total sales using a dictionary with quantity and price.
