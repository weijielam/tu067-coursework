'''
Submission Info:
- Student ID: x00231125
- Name: Wei Jie Lam
- Lab 9
'''
from abc import ABC, abstractmethod

# Init Constants
DEFAULT_RESULT = 0.0

# Assessment superclass
class Assessment(ABC):
    # Initialisation method
    def __init__(self, student_name: str, 
                 student_id: str, 
                 result: float):
        
        self.__student_name = student_name
        self.__student_id = student_id
        
        if (0 <= result <= 100):
            self.__result = result
        else:
            self.__result = DEFAULT_RESULT
    
    # Getter and Setter Methods
    def get_student_name(self):
        return self.__student_name
    
    def get_student_id(self):
        return self.__student_id

    def get_result(self):
        return self.__result
    
    def set_student_name(self, student_name: str):
        self.__student_name = student_name

    def set_student_id(self, student_id: str):
        self.__student_id = student_id
        
    def set_result(self, result: float):
        self.__result = result
                
    # Print Abstract method (no implementation)
    @abstractmethod
    def print(self):
        # Please implement in subclass
        pass

# CA subclass
class CA(Assessment):
    def __init__(self, student_name: str, 
                 student_id: str, 
                 result: float, 
                 elapsed_days: int):
        
        super().__init__(student_name, student_id, result)

        # ensure all values are 0 or greater
        if elapsed_days < 0:
            elapsed_days = 0
        self.__elapsed_days = elapsed_days
    
    # Getter and Setter methods
    def get_elapsed_days(self):
        return self.__elapsed_days
    
    def set_elapsed_days(self, elapsed_days: int):
        self.__elapsed_days = elapsed_days
    
    # Print method
    def print(self):
        print("CA Assessment")
        print(f"student_name: {self.get_student_name()}")
        print(f"student_id: {self.get_student_id()}")
        print(f"result: {self.get_result()}")
        print(f"elapsed_days: {self.get_elapsed_days()}")

# Examination subclass
class Examination(Assessment):
    def __init__(self, student_name: str,
                 student_id: str,
                 result: float, 
                 exam_date: str, 
                 exam_time: str):
        
        super().__init__(student_name, student_id, result)
        
        self.__exam_date = exam_date
        self.__exam_time = exam_time
        
    # Getter and Setter methods
    def get_exam_date(self):
        return self.__exam_date
    
    def get_exam_time(self):
        return self.__exam_time
    
    def set_exam_date(self, exam_date: str):
        self.__exam_date = exam_date
        
    def set_exam_time(self, exam_time: str):
        self.__exam_time = exam_time

    def print(self):
        print("Examination Assessment")
        print(f"student_name: {self.get_student_name()}")
        print(f"student_id: {self.get_student_id()}")
        print(f"result: {self.get_result()}")
        print(f"exam_date: {self.get_exam_date()}")
        print(f"exam_time: {self.get_exam_time()}")

# Test Case as specified in requirements
if __name__ == "__main__":
    # TASK 1
    # Create two CAs, one over two weeks and one in class
    print("Task 1")
    print("----------")
    ca_01 = CA("John Smith", "A12345", 70, elapsed_days=14)
    ca_02 = CA("John Smith", "A12345", 70, elapsed_days=0)

    # Create Examination
    exam = Examination("John Smith", "A12345", 70, exam_date="2025-12-31", exam_time="09:00")

    # Print Assessment details
    ca_01.print()
    ca_02.print()
    exam.print()

    # Set CA and Exam weighing
    ca_weighing = 0.25
    exam_weighing = 0.5
    # Calculate overall result
    result = (ca_01.get_result() * ca_weighing) + (ca_02.get_result() * ca_weighing) + (exam.get_result() * exam_weighing)
    print(f"Overall result: {result:.2f}%")
    
    # TASK 2
    print("Task 2")
    print("----------")
    
    # Create a list
    assessments = []
    
    # Get number of assessments from user
    number_of_assessments = int(input("Please enter number_of_assessments: "))
    
    # Create assessments based on user choice
    for i in range(number_of_assessments):
        print(f"Assessment: {i+1}")
        print(f"-----------------")
        
        # Get Assessment input variables
        assessment_type = input("Enter type (ca/exam): ").strip().lower()
        student_name = input("student_name: ")
        student_id = input("student_id: ")
        result = float(input("result: "))
        
        # Parse assessment type:
        if assessment_type == "ca":
            elapsed_days = int(input("elapsed_days (0 for in-class): "))
            assessments.append(CA(student_name, student_id, result, elapsed_days))
        elif assessment_type == "exam":
            exam_date = input("exam_date: ")
            exam_time = input("exam_time: ")
            assessments.append(Examination(student_name, student_id, result, exam_date, exam_time))
        # Default to in-class CA if incorrect assessment type is put in
        else:
            print("Invalid type, defaulting to in-class CA")
            assessments.append(CA(student_name, student_id, result, 0))

    # Print all using base class reference
    for i, assessment in enumerate(assessments, 1):
        print("-----------------")
        print(f"Assessment {i}:")
        # Calls implemented print() method
        assessment.print() 
        print("-----------------")