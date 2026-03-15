# Submission Info:
# Software Development Principles
# - Student ID: x00231125
# - Name: Wei Jie Lam
# - Lab: 5
# - Question: 1
#
# Create a class called Student with the following attributes:
#   studentId
#   name
#   subject
#   ca1Result
#   ca2result
# 
# Create a print definition in the student class to print the attributes
# 
# Test the class, by creating one instance of the Student class. Set all attribute values and then
# using the class print definition, print out the students details

class Student:
    # Initialisation method
    def __init__(self, studentId, name, subject, ca1Result, ca2Result):
        self.__studentId = studentId
        self.__name = name
        self.__subject = subject
        self.__ca1Result = ca1Result
        self.__ca2Result = ca2Result
    
    # Print method for student
    def print(self):
        print(f"studentId: {self.__studentId}")
        print(f"name: {self.__name}")
        print(f"subject: {self.__subject}")
        print(f"ca1Result: {self.__ca1Result}")
        print(f"ca2Result: {self.__ca2Result}")
    
    # Getter and setter methods
    def get_studentId(self):
        return self.__studentId
    
    def get_name(self):
        return self.__name
    
    def get_subject(self):
        return self.__subject

    def get_ca1Result(self):
        return self.__ca1Result
    
    def get_ca2Result(self):
        return self.__ca2Result
    
    def set_studentId(self, studentId):
        self.__studentId = studentId
    
    def set_name(self,name):
        self.__name = name
    
    def set_subject(self, subject):
        self.__subject = subject
    
    def set_ca1Result(self, ca1Result):
        self.__ca1Result = ca1Result

    def set_ca2Result(self, ca2Result):
        self.__ca2Result = ca2Result



if __name__ == "__main__":
    # Create instance of Student class
    student = Student(1, "John Doe", "Computer Science", 60, 70)
    student.print()