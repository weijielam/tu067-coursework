"""
Submission Info:
- Student ID: x00231125
- Name: Wei Jie Lam
- Lab: 8
- Exercise: 1

Program Description: 
Design and develop a program that calculates the factorial of a number, while also printing
the solution out. You MUST use a (hint: single) loop to complete this program.
A factorial is: 5! (! means factorial)
Input: 5
Output:
5 x 4 x 3 x 2 x 1 = 120

Problem Inputs:
- Number : Integer
Problem Outputs:
- Factorial : Integer

Algorithm:

factorial = 1
for (i = 1; i < number + 1; i++) {
    factorial = factorial * index
}
return factorial

Sample Inputs/Outputs:
0! = 1
1! = 1
2! = 2
3! = 6
5! = 120
"""

def factorial(number):
    factorial = 1
    for index in range(1, number + 1):
        factorial = factorial * index
    return factorial
        
if __name__ == "__main__":
    number = int(input("Enter number: "))
    if(number >= 0):
        result = factorial(number)
        print("factorial: ", result)
    else:
        print("ERROR. INVALID NUMBER")
