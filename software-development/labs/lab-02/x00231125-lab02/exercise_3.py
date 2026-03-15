"""
Submission Info:
- Student ID: x00231125
- Name: Wei Jie Lam
- Lab: 2
- Exercise: 3

Program Description:
Design and write a program that assigns two floating point numbers and prints their sum,
difference, and the product.

Problem Inputs:
- Number A: Float (Decimal)
- Number B: Float (Decimal)

Problem Outputs:
- Sum: Float (Decimal)
- Difference: Float (Decimal)
- Product: Float (Decim)

Algorithm:
- Take Number A, Number B as inputs from user
- Calculate the Sum, Difference and Product using the following formulas
    Sum = A + B
    Difference = A - B
    Product = A * B
- Return Sum, Difference and Product

Other Information:
- Sum, Difference and Product are returned in a tuple

Sample Inputs/Outputs:
- sum_difference_and_product(0, 0): {'sum': 0, 'difference': 0, 'product': 0}
- sum_difference_and_product(1, 1): {'sum': 2.0, 'difference': 0, 'product': 1.0}
- sum_difference_and_product(1.5, 2): {'sum': 3.5, 'difference': -0.5, 'product': 3}
- sum_difference_and_product(-5.0, 7.0): {'sum': 2.0, 'difference': -12.0, 'product': -35.0}
"""

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def sum_difference_and_product(a, b):
    sum = add(a,b)
    difference = subtract(a,b) 
    product = multiply(a,b) 
    return {"sum": sum, "difference": difference, "product": product}

if __name__ == "__main__":
    a = float(input("Enter Number A: "))
    b = float(input("Enter Number B: "))
    print(sum_difference_and_product(a, b))