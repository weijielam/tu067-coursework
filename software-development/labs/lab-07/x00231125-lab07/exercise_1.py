"""
Submission Info:
- Student ID: x00231125
- Name: Wei Jie Lam
- Lab: 7
- Exercise: 1

Program Description: 
Create a program that calculates a Fibonacci sequence. 
A Fibonacci sequence is characterized by the fact that every number after the 
first two is the sum of the two preceding ones. 
For example, a Fibonacci sequence with 12 numbers is: 
1,1,2,3,5,8,13,21,34,55,89,144

Problem Inputs:
- Numbers : Integer
Problem Outputs:
- Sequence: Array

Other Information:
0,1,2,3,5,8,13,21,34,55,89
should be the correct fibonacci sequence? 

Sample Inputs/Outputs:

"""

def fibonacci_sequence(numbers):
    a = 0
    b = 1
    sequence = []
    for index in range(numbers):
        sequence.append(a)
        a, b = b, a + b
    return sequence
        
    
if __name__ == "__main__":
    numbers = int(input("Enter amount of terms in sequence: "))
    if(numbers >= 1):
        result = fibonacci_sequence(numbers)
        print(result)
    else:
        print("ERROR. INVALID NUMBER")
