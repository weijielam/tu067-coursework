"""
Submission Info:
- Student ID: x00231125
- Name: Wei Jie Lam
- Lab: 4
- Exercise: 1

Program Description: 
Design & develop a program which asks the user to type in an integer and prints a message saying 
whether it is odd or even.

Problem Inputs:
- Number: Integer

Problem Outputs:
- Odd/Even indicator: String

Algorithm:
- Take Number as input from user
- Modulus division the Number by 2
- If result is 

Other Information:
- N/A

Sample Inputs/Outputs:
- even_or_odd(1): Odd

"""

def even_or_odd(number):
    if (int(number) % 2 == 0):
        return "even"
    else:
        return "odd"
    
if __name__ == "__main__":
    number = int(input("Enter number (integer): "))
    result = even_or_odd(number)
    print(result)
