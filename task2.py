"""
Takes a user's first name and last name as input.
Concatenates the first name and last name into a full name
Prints a personalized greeting message using the full name
"""

first_name = input("Enter your first name: ")
last_name = input("Enter your last name: ")

full_name = first_name + " " + last_name

print()
print("Hello, " + full_name + "! Welcome to the Python program.")
