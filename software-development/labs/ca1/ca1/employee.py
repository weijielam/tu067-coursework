"""
Submission Info:
- Student ID: x00231125
- Name: Wei Jie Lam
- CA1

Employee:
Class representation of an Employee
Object will contain:
- Employee Name  
- Employee ID  
- Employee Position  
- Employee Salary  
- Hours Worked (Per Week)

"""
class Employee:
    # Employee Constructor
    def __init__(self, employee_id, name, position, salary, hours_worked):
        self.employee_id = employee_id
        self.name = name
        self.position = position
        self.salary = salary
        self.hours_worked = hours_worked

    # Getter and Setter Methods
    def get_employee_id(self):
        return self.employee_id

    def get_name(self):
        return self.name

    def get_position(self):
        return self.position

    def get_salary(self):
        return self.salary

    def get_hours_worked(self):
        return self.hours_worked

    def set_employee_id(self, employee_id):
        self.employee_id = employee_id

    def set_name(self, name):
        self.name = name

    def set_position(self, position):
        self.position = position

    def set_salary(self, salary):
        self.salary = salary

    def set_hours_worked(self, hours_worked):
        self.hours_worked = hours_worked

    # Representation Methods
    def __str__(self):
        return f'Employee ID {self.employee_id} name is {self.name} and their position is {self.position}. Their salary is {self.salary} and they work {self.hours_worked} hours per week.'

    def __repr__(self):
        return f'Employee(\'{self.employee_id}\', {self.name}, {self.position}, {self.salary}, {self.hours_worked})'
