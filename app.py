# Study Time Tracker Program
# Task: Ask the user for daily study hours, safely convert input to a number,
# calculate estimated weekly study hours, and display the result clearly.

# Task 1 - Simple startup message
print("Welcome to my Python program!")

# Task 2 - Ask the user how many hours they studied today
hours = input("How many hours did you study today? ")

# Task 3 - Convert input to a number with - Task 5 - error handling
try:
    hours = float(hours)
except ValueError:
    print("Please enter a valid number.")
    exit()

# Task 3 - Perform a calculation: estimate weekly study hours
weekly_hours = hours * 7

# Task 4 - Display the result in clear language
print(f"You are on track to study {weekly_hours} hours this week.")
# Task 6 - Code cleaned, commented, and ready for submission