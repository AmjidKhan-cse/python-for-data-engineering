# Topic: Exception Handling
# Purpose: Handle errors without unexpectedly stopping a program.
# Data Engineering connection: Incoming datasets may contain invalid
# values, missing information, or incorrect data types.


# 1. Basic try and except
# try runs code that might produce an error.
# except handles the error if it occurs.

try:
    number = int("100")
    print("Number:", number)

except ValueError:
    print("Invalid number!")


# 2. Handling invalid data
# Real datasets sometimes contain text where numbers are expected.

data = ["100", "200", "abc", "400"]

for value in data:
    try:
        number = int(value)
        print("Processed value:", number)

    except ValueError:
        print("Skipping invalid value:", value)


# 3. Using else
# else runs only when no exception occurs.

try:
    salary = float("45000")
    
except ValueError:
    print("Invalid salary!")

else:
    print("Valid salary:", salary)


# 4. Using finally
# finally runs whether an exception occurs or not.
# It is often used for cleanup operations.

try:
    number = int("250")
    print("Converted number:", number)

except ValueError:
    print("Conversion failed!")

finally:
    print("Processing attempt completed.")


# 5. Handling division errors
# ZeroDivisionError occurs when dividing by zero.

try:
    total_sales = 10000
    number_of_days = 0

    average = total_sales / number_of_days

    print("Average sales:", average)

except ZeroDivisionError:
    print("Cannot divide by zero!")


# 6. Handling multiple exception types
# Different errors can require different handling.

try:
    value = int("abc")
    result = 100 / value

except ValueError:
    print("The input must be a valid number.")

except ZeroDivisionError:
    print("The number cannot be zero.")


# 7. Processing a dataset safely
raw_data = ["10", "20", "abc", "40", "xyz", "50"]

clean_data = []

for record in raw_data:
    try:
        converted_record = int(record)
        clean_data.append(converted_record)

    except ValueError:
        print("Invalid record skipped:", record)

print("Clean dataset:", clean_data)
print("Total valid records:", len(clean_data))


# PRACTICE CHALLENGES
# 1. Convert the string "500" into an integer using try and except.
# 2. Try converting "hello" into an integer and handle ValueError.
# 3. Create a list ["10", "20", "abc", "30"] and keep valid numbers.
# 4. Handle ZeroDivisionError when dividing two numbers.
# 5. Use else to print a message when conversion succeeds.
# 6. Use finally to print "Data processing completed."
