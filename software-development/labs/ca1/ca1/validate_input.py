"""
Submission Info:
- Student ID: x00231125
- Name: Wei Jie Lam
- CA1

Validate Input
Methods for taking input of different instance variables for employees

Pseudocode
while (True):
    Prompt user for input
        if input is valid:
            return input
        else prompt user again to enter value correctly
"""

def employee_id():
    while (True):
        try:
            employee_id = str(input("Enter employee ID: "))
            # Ensure employee_id is not empty string or just spaces
            if (employee_id.strip() == ""):
                print("Please input valid ID.")
            else:
                return employee_id
        except ValueError:
            print("Invalid input. Please enter a valid ID.")

def name():
    while (True):
        try:
            name = str(input("Enter name: "))
            # Ensure name is not empty string
            if (name.strip() == ""):
                print("Please input valid name.")
            else:
                return name
        except ValueError:
            print("Invalid input. Please enter a valid name.")

def position():
    while (True):
        try:
            position = str(input("Enter position: "))
            if (position.strip() == ""):
                print("Please input valid position.")
            else:
                return position
        except ValueError:
            print("Invalid input. Please enter a valid position.")
    
def salary():
    while (True):
        try:
            salary = round(float(input("Enter salary: ")), 2)
            # Ensure salary is non-negative
            if salary >= 0:
                return salary
            else:
                print("Salary cannot be negative. Please enter a valid salary.")
        except ValueError:
            print("Invalid input. Please enter a valid salary.")

def hours_worked():
    while (True):
        try:
            hours = int(input("Enter hours: "))
            # Ensure hours is non-negative
            if hours >= 0:
                return hours
            else:
                print("Hours cannot be negative. Please enter a valid time amount.")
        except ValueError:
            print("Invalid input. Please enter valid time amount.")


