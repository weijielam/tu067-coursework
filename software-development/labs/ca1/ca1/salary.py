"""
Submission Info:
- Student ID: x00231125
- Name: Wei Jie Lam
- CA1

Hours Worked | Percentage of Salary | Value to Return
0-9     90%     0.9
10-30   100%    1.0
31-35   105%    1.05
36-45   110%    1.10
46      120%    1.20
"""

MANAGER_BONUS_PERCENTAGE = 0.1

def get_percentage(hours_worked):
    if (hours_worked >= 0 and hours_worked <= 9):
        return 0.9
    elif (hours_worked >= 10 and hours_worked <= 30):
        return 1.0
    elif (hours_worked >= 31 and hours_worked <= 35):
        return 1.05
    elif (hours_worked >= 36 and hours_worked <= 45):
        return 1.10
    elif (hours_worked >= 46):
        return 1.20
    else:
        return 0

def calculate_total_salary(salary, percentage, is_manager):
    total_salary = salary * percentage
    if (is_manager):
        total_salary += (total_salary * MANAGER_BONUS_PERCENTAGE)
    
    return total_salary