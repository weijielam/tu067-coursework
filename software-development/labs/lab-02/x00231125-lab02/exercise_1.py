"""
Submission Info:
- Student ID: x00231125
- Name: Wei Jie Lam
- Lab: 2
- Exercise: 1

Program Description: 
- Write a program to convert 35 degrees Fahrenheit to degrees Celsius.

Problem Inputs:
- Fahrenheit: Float (Decimal)

Problem Outputs:
- Celsius: Float (Decimal)

Algorithm:
- Take fahrenheit as input from user
- Calculate the value in celsius with the following formula: 
    Celsius = (5/9) * (Fahrenheit - 32)
- Return Celsius value

Other Information:
- N/A

Sample Inputs/Outputs:
- fahrenheit_to_celsius(35): 1.6666666666666667
- fahrenheit_to_celsius(32): 0.0
- fahrenheit_to_celsius(98.6): 37.0
- fahrenheit_to_celsius(212): 100.0
"""

def fahrenheit_to_celsius(fahrenheit):
    MELTING_POINT = 32.0
    RATIO = 5/9
    celsius = RATIO * (fahrenheit - MELTING_POINT)
    return celsius

if __name__ == "__main__":
    fahrenheit = float(input("Enter fahrenheit value: "))
    celsius = fahrenheit_to_celsius(fahrenheit)
    print(celsius)
