class Employee:
    # attributes
    name = ""
    employee_id = ""
    department = ""
    salary = 0.0
    
    # Definitions
    def print_details(self):
        print("*******************************************")
        print("*            Employee Details             *")
        print("*******************************************")
        print("Name:\t\t", self.name)
        print("Employee ID:", self.employee_id)
        print("Department:\t", self.department)
        print("Salary:\t\t", self.salary)
        print("\n")

# Creating the instances
employee1 = Employee()
employee2 = Employee()

# Updating attributes from employee1
employee1.name = "Shóna Nunez"
employee1.employee_id = "008"
employee1.department = "Computing"
employee1.salary = 10000

# Printing employee1 attributes
employee1.print_details()

# Updating attributes for employee2
employee2.name = "Elon Musk"
employee2.employee_id = "001"
employee2.department = "DOGE"
employee2.salary = 10000000000

# Printing employee2 attributes
employee2.print_details()