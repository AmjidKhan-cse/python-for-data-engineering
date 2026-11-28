# 14_file_handling.py
# Topic: File Handling
# Purpose: Learn how to create, read, write, and update files.
# Data Engineering connection: Data pipelines often read raw files,
# process their contents, and save cleaned results.


# 1. Writing data into a text file
# "w" means write mode.
# It creates a file or replaces its existing contents.

with open("sales.txt", "w") as file:
    file.write("1000\n")
    file.write("1500\n")
    file.write("2000\n")

print("Sales data written successfully.")


# 2. Reading data from a file
# "r" means read mode.
# with automatically closes the file when the block ends.

with open("sales.txt", "r") as file:
    content = file.read()

print("File contents:")
print(content)


# 3. Reading lines separately
# readlines() returns the file's lines as a list.

with open("sales.txt", "r") as file:
    records = file.readlines()

print("Sales records:", records)


# 4. Appending new data
# "a" adds information without replacing existing contents.

with open("sales.txt", "a") as file:
    file.write("2500\n")

print("New sales record added.")


# 5. Reading the updated file
with open("sales.txt", "r") as file:
    updated_content = file.read()

print("Updated sales data:")
print(updated_content)


# 6. Processing file data
# File contents are initially read as strings.
# Convert them into numbers before performing calculations.

sales = []

with open("sales.txt", "r") as file:
    for line in file:
        value = line.strip()

        if value:
            sales.append(int(value))

print("Processed sales:", sales)
print("Total sales:", sum(sales))
print("Number of records:", len(sales))


# 7. Saving processed data into another file
# We save the calculated result for future use.

total_sales = sum(sales)

with open("sales_summary.txt", "w") as file:
    file.write(f"Total sales: {total_sales}\n")
    file.write(f"Total records: {len(sales)}\n")

print("Sales summary saved successfully.")


# PRACTICE CHALLENGES
# 1. Create a file called students.txt.
# 2. Write three student names into that file.
# 3. Read the file and print its contents.
# 4. Append a fourth student name.
# 5. Read the updated file using readlines().
# 6. Create a file containing five numerical sales values.
# 7. Read those values, convert them into integers,
#    and calculate their total and average.
