from decimal import Decimal
"""
Submission Info:
- Student ID: x00231125
- Name: Wei Jie Lam
- Lab: 3
- Exercise: 3

Program Description:
Design and develop a program that calculates the motor tax fee for a vehicle based on its engine size 
as input by the user.

Problem Inputs:
- Engine Size: Integer

Problem Outputs:
- Cost: Integer

Algorithm:
- Take Engine Size as input from user
- Using if/elseif/else statements, determine what size category the engine belongs to
- Return the appropriate motor tax fee for the engine size

Sample Inputs/Outputs:
motor_tax_fee(999): 150
motor_tax_fee(1001): 175
motor_tax_fee(1201): 200
motor_tax_fee(1401): 250
motor_tax_fee(1601): 300
motor_tax_fee(1801): 350
motor_tax_fee(2001): 500
"""

def motor_tax_fee(engine_size):
    if engine_size <= 1000:
        return 150
    elif engine_size >= 1001 and engine_size <= 1200:
        return 175
    elif engine_size >= 1201 and engine_size <= 1400:
        return 200
    elif engine_size >= 1401 and engine_size <= 1600:
        return 250
    elif engine_size >= 1601 and engine_size <= 1800:
        return 300
    elif engine_size >= 1801 and engine_size <= 2000:
        return 350
    else:
        return 500

if __name__ == "__main__":
    engine_size = int(input("Enter the engine size: "))
    print(motor_tax_fee(engine_size))