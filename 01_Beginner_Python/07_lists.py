
# 07_lists.py
# Topic: Lists
# Purpose: Store and manage multiple values in one variable.
# Data Engineering connection: Lists can hold records, sales values,
# customer names, temperatures, and other datasets.

# 1. Creating a list
# A list stores multiple values in an ordered collection.
daily_sales = [1200, 1500, 1800, 2000]

print("Daily sales:", daily_sales)


# 2. Accessing list elements
# Indexing starts from 0 in Python.
print("First sale:", daily_sales[0])
print("Second sale:", daily_sales[1])
print("Last sale:", daily_sales[-1])


# 3. Updating list elements
# Lists are mutable, meaning their values can be changed.
daily_sales[0] = 1300

print("Updated sales:", daily_sales)


# 4. Adding new records
# append() adds one new element at the end of a list.
daily_sales.append(2200)

print("After adding a sale:", daily_sales)


# 5. Removing records
# remove() deletes the first matching value.
daily_sales.remove(1500)

print("After removing a sale:", daily_sales)


# 6. Useful list operations
# len() counts records; sum() calculates their total.
print("Number of records:", len(daily_sales))
print("Total sales:", sum(daily_sales))
print("Highest sale:", max(daily_sales))
print("Lowest sale:", min(daily_sales))


# 7. Processing a list with a loop
# A loop lets us process each record individually.
for sale in daily_sales:
    print("Sale record:", sale)


# 8. Filtering records
# Create a new list containing only sales above 1500.
high_sales = []

for sale in daily_sales:
    if sale > 1500:
        high_sales.append(sale)

print("High sales:", high_sales)


# 9. Sorting records
# sorted() returns a new sorted list without changing the original.
sorted_sales = sorted(daily_sales)

print("Sorted sales:", sorted_sales)


# PRACTICE CHALLENGES
# 1. Create a list of five student marks and print the list.
# 2. Print the first and last elements of that list.
# 3. Add another mark using append().
# 4. Calculate the total and average of the marks.
# 5. Create a new list containing only marks greater than 70.
# 6. Sort the marks in ascending order.
