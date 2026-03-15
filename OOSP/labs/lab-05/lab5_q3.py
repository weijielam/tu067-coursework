# Submission Info:
# Software Development Principles
# - Student ID: x00231125
# - Name: Wei Jie Lam
# - Lab: 5
# - Question: 3
#
# Building upon Q1 and Q2. 
# You can assume that the instance of the Student and the instance
# of the PrintCard are related. 
# That is to say that the Print Card is the Students print card.
# Then (using both instances only): 
#   Calculate the average of the Students 2 CA grades. 
#   If the students average CA grade is >= 70, 
#   you may add a bonus of 400 credits to the PrintCard.
#   Then print the PrintCard credits to confirm if this code worked successfully.

from lab5_q1 import Student 
from lab5_q2 import PrintCard 

# Validate printcard belongs to student
def match_student_and_printcard(student, printcard):
    return student.get_studentId() == printcard.get_accountNumber()    
    
if __name__ == "__main__":
    # Initialize instances of Student and PrintCard
    student_01 = Student(1, "John Doe", "Computer Science", 50, 50)
    student_02 = Student(2, "Jane Smith", "Computer Science", 70, 70)
    printcard_01 = PrintCard(1, "SecurePassword1!", 100)
    printcard_02 = PrintCard(2, "SecurePassword2!", 100)
    
    # Put student and printcards into list 
    students_printcards = [(student_01, printcard_01), (student_02, printcard_02)]

    # Iterate through student/printcard pairings
    for student, printcard in students_printcards:
        # Validate printcard belongs to student
        if match_student_and_printcard(student, printcard):
            ca_average = (student.get_ca1Result() + student.get_ca2Result())/2
            # Add 400 credits if CA Average is >= 70
            if ca_average >= 70:
                printcard.set_numberOfCredits(printcard.get_numberOfCredits() + 400)
            print(printcard.get_numberOfCredits())
    
