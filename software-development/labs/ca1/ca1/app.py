"""
Submission Info:
- Student ID: x00231125
- Name: Wei Jie Lam
- CA1

Program Description:


Pseudocode:
while (true):
    prompt user to input option
    if (option == 'a'):
        Prompt user to input the following:
        Employee Name
            Validate Name
        Employee ID
            Validate Employee ID
        Employee Position
            Validate Position
        Employee Salary
            Validate Salary
        Hours Worked
            Validate Hours Worked
        
        Prompt user to confirm to add user
            if "Yes": add Employee to Employee Array
            else: go back to menu

    # List Employees
    elif (option == 'l'):
        Print Table Headers
        For Employee in Employee List
            Print Employee Information

    # Quit Option
    elif (option == 'q'):
        quit program
"""

import os
import validate_input
from employee import Employee
from salary import get_percentage, calculate_total_salary

# Employee information stored in empty array
employees = []

# Command line helper function to clear screen
def cls():
    os.system('cls' if os.name=='nt' else 'clear')

# Helper function to validate "y/n" input
def string2bool(v):
  return v.lower() in ("y")

if __name__ == "__main__":
    # Start program
    while (True):
        # Prompt user for CLI input
        print("(a) Add New Employee | (l) List All Employees | (q) Quit Application")
        cli_option = str(input("Enter option: "))
        # Clear command line
        cls()

        # Add new employee
        if (cli_option == "a"):
            # Get instance params
            employee_id = validate_input.employee_id()
            name = validate_input.name()
            position = validate_input.position()
            salary = validate_input.salary()
            hours_worked = validate_input.hours_worked()

            # Confirm if user wants to add employee
            confirm = str(input("Are you sure you want to add EMPLOYEE (y/n): "))
            if (string2bool(confirm)):
                employee = Employee(employee_id, name, position, salary, hours_worked)
                employees.append(employee)
            else:
                print("Employee not added")

        # List All Employees
        elif (cli_option == "l"):
            print("List All Employees")
            print("#, Name, ID, Position, Salary, Hours Worked, Total Salary")
            for index, employee in enumerate(employees, start=1):

                # Calculate Total Salary
                percentage = get_percentage(employee.get_hours_worked())
                is_manager = 'manager' in employee.get_position().lower()
                salary = employee.get_salary()
                total_salary = calculate_total_salary(salary, percentage, is_manager)

                # Display Employee Information
                print(
                    "{index}, {name}, {emp_id}, {position}, {salary:0.2f}, {hours_worked}, {total_salary:0.2f}".format(
                        index = index,
                        name = employee.get_name(),
                        emp_id = employee.get_employee_id(),
                        position = employee.get_position(),
                        salary = employee.get_salary(),
                        hours_worked = employee.get_hours_worked(),
                        total_salary = total_salary
                    )
                )
        # Quit Application / Exit Loop
        elif (cli_option == "q"):
            print("Goodbye!")
            break

        # Invalid input. User will be prompted again.
        else:
            print("INVALID OPTION")
