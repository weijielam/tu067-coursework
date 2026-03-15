class Employee:
    # attributes
    name = ""
    employee_id = ""
    department = ""
    salary = 0.0

# Creating the instances
employee1 = Employee()
employee2 = Employee()
bob = Employee()

# Updating attributes from employee1
employee1.name = "Shóna Nunez"
employee1.employee_id = "008"
employee1.department = "Computing"
employee1.salary = 10000

# Updating attributes for employee2
employee2.name = "Elon Musk"
employee2.employee_id = "001"
employee2.department = "DOGE"
employee2.salary = 10000000000

# Printing employee1 attributes
print(employee1.name)
print(employee1.employee_id)
print(employee1.department)
print(employee1.salary)

# Printing employee2 attributes
print(employee2.name)
print(employee2.employee_id)
print(employee2.department)
print(employee2.salary)