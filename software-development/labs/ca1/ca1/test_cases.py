import unittest
from employee import Employee
from salary import get_percentage, calculate_total_salary

"""
Submission Info:
- Student ID: x00231125
- Name: Wei Jie Lam
- CA1

Unit tests for the different classes, methods I have written 
- TestEmployee: unit tests for getter and string rep methods for Employee class
- TestSalary: unit tests for percentage and salary calculation
"""

class TestEmployee(unittest.TestCase):
    # Initialise Test Variables
    def setUp(self):
        self.employee_01 = Employee(11011, "Shóna Nunez", "Lecturer", 12345.43, 33)
        self.employee_02 = Employee(12345, "James Doody", "Manager", 36589.65, 46)

    # Test Getter Methods
    def test_get_employee_id(self):
        self.assertEqual(self.employee_01.get_employee_id(), 11011)
        self.assertEqual(self.employee_02.get_employee_id(), 12345)

    def test_get_name(self):
        self.assertEqual(self.employee_01.get_name(), "Shóna Nunez")
        self.assertEqual(self.employee_02.get_name(), "James Doody")

    def test_get_position(self):
        self.assertEqual(self.employee_01.get_position(), "Lecturer")
        self.assertEqual(self.employee_02.get_position(), "Manager")

    def test_get_salary(self):
        self.assertEqual(self.employee_01.get_salary(), 12345.43)
        self.assertEqual(self.employee_02.get_salary(), 36589.65)

    def test_get_hours_worked(self):
        self.assertEqual(self.employee_01.get_hours_worked(), 33)
        self.assertEqual(self.employee_02.get_hours_worked(), 46)

    # Test String Representation Methods
    def test_str(self):
        self.assertEqual(self.employee_01.__str__(), "Employee ID 11011 name is Shóna Nunez and their position is Lecturer. Their salary is 12345.43 and they work 33 hours per week.")
        self.assertEqual(self.employee_02.__str__(), "Employee ID 12345 name is James Doody and their position is Manager. Their salary is 36589.65 and they work 46 hours per week.")
    
    def test_repr(self):
        self.assertEqual(self.employee_01.__repr__(), "Employee('11011', Shóna Nunez, Lecturer, 12345.43, 33)")
        self.assertEqual(self.employee_02.__repr__(), "Employee('12345', James Doody, Manager, 36589.65, 46)")

class TestSalary(unittest.TestCase):
    # Test Percentage Calculation
    # Ensure all Hours Worked possibilities are handled
    def test_get_percentage(self):
        self.assertEqual(get_percentage(-1), 0)
        self.assertEqual(get_percentage(0), 0.9)
        self.assertEqual(get_percentage(9), 0.9)
        self.assertEqual(get_percentage(10), 1)
        self.assertEqual(get_percentage(30), 1)
        self.assertEqual(get_percentage(31), 1.05)
        self.assertEqual(get_percentage(35), 1.05)
        self.assertEqual(get_percentage(36), 1.10)
        self.assertEqual(get_percentage(45), 1.10)
        self.assertEqual(get_percentage(46), 1.20)

    # Test Total Salary Calculation
    def test_calculate_total_salary(self):        
        self.assertEqual(calculate_total_salary(12345.43, 1.05, False), 12962.701500000001)
        self.assertEqual(calculate_total_salary(36589.65, 1.20, True), 48298.338)

if __name__ == "__main__":
    unittest.main()
