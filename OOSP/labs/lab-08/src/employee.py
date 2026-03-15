'''
Submission Info:
- Student employee_number: x00231125
- Name: Wei Jie Lam
- Lab 8
'''
# Init Constants
TYPE_Trainee = "Trainee"
DEFAULT_NAME = "UNKNOWN"
DEFAULT_EMPLOYEE_NUMBER = 0
DEFAULT_WAGES_PER_HOUR = 10.0
DEFAULT_HOURS_PER_WEEK = 40.0
DEFAULT_TRAINING_HOURS = 0.0
DEFAULT_TRAINING_WAGES = 5.0

# Employee superclass
class Employee:
    # Initialisation method
    def __init__(self, name: str = DEFAULT_NAME, 
                 employee_number: int = DEFAULT_EMPLOYEE_NUMBER, 
                 wages_per_hour: float = DEFAULT_WAGES_PER_HOUR, 
                 hours_per_week: int = DEFAULT_HOURS_PER_WEEK):
        
        self.__name = name
        self.__employee_number = employee_number
        
        # ensure all values are 0 or greater
        if wages_per_hour < 0:
            self.__wages_per_hour = DEFAULT_WAGES_PER_HOUR
        if hours_per_week < 0:
            self.__hours_per_week = DEFAULT_HOURS_PER_WEEK
        
        self.__wages_per_hour = wages_per_hour
        self.__hours_per_week = hours_per_week
    
    # Getter and Setter Methods
    def get_name(self):
        return self.__name
    
    def get_employee_number(self):
        return self.__employee_number

    def get_wages_per_hour(self):
        return self.__wages_per_hour
    
    def get_hours_per_week(self):
        return self.__hours_per_week
    
    def set_name(self, name: str):
        self.__name = name
        
    def set_employee_number(self, employee_number: int):
        self.__employee_number = employee_number
    
    def set_wages_per_hour(self, wages_per_hour: float):
        if wages_per_hour < 0:
            self.__wages_per_hour = DEFAULT_WAGES_PER_HOUR
        self.__wages_per_hour = wages_per_hour

    def set_hours_per_week(self, hours_per_week: float):
        if hours_per_week < 0:
            self.__hours_per_week = DEFAULT_HOURS_PER_WEEK
        self.__hours_per_week = hours_per_week
    
    # Salary = wages per hour * hours per week
    def calculate_salary(self):
        return (self.get_wages_per_hour() * self.get_hours_per_week())

    # Display details method
    def print(self):
        print("Employee:")
        print(f"name: {self.get_name()}")
        print(f"employee_number: {self.get_employee_number()}") 
        print(f"wages_per_hour: {self.get_wages_per_hour()}")
        print(f"hours_per_week: {self.get_hours_per_week()}")
        print(f"salary: {self.calculate_salary()}")

# Trainee subclass
class Trainee(Employee):
    # Initialisation method
    def __init__(self, name: str = DEFAULT_NAME, 
                employee_number: int = DEFAULT_EMPLOYEE_NUMBER, 
                wages_per_hour: float = DEFAULT_WAGES_PER_HOUR, 
                hours_per_week: int = DEFAULT_HOURS_PER_WEEK,
                training_hours: int = DEFAULT_TRAINING_HOURS):
        
        # Call superclass init method
        super().__init__(name, employee_number, wages_per_hour, hours_per_week)
        
        # Validate training_hours
        if training_hours < 0:
            __training_hours = DEFAULT_TRAINING_HOURS
        self.__training_hours = training_hours
    
    # Getter and Setter methods
    def get_training_hours(self):
        return self.__training_hours
    
    def set_training_hours(self, training_hours: float):
        self.__training_hours = training_hours
        
    def calculate_training_salary(self):
        return (self.get_training_hours() * DEFAULT_TRAINING_WAGES)
        
    # Salary = (wages per hour * hours per week) + (training salary)    
    def calculate_salary(self):
        return (super().calculate_salary() + (self.calculate_training_salary()))

    # Display details method                
    def print(self):
        print("Trainee:")
        print(f"name: {self.get_name()}")
        print(f"employee_number: {self.get_employee_number()}") 
        print(f"wages_per_hour: {self.get_wages_per_hour()}")
        print(f"hours_per_week: {self.get_hours_per_week()}")
        print(f"training_hours: {self.get_training_hours()}")
        print(f"salary (incl. training): {self.calculate_salary()}")

# Test Case as specified in requirements
if __name__ == "__main__":
    # Create Employee, Trainee objects
    employee_tom = Employee("Tom", 1, 20, 40)
    trainee_karen = Trainee("Karen", 2, 10, 32, 8)

    # Expected Salary - 800
    employee_tom.print()
    
    # Expected Salary - 360
    trainee_karen.print()
