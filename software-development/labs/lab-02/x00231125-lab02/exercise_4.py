"""
Submission Info:
- Student ID: x00231125
- Name: Wei Jie Lam
- Lab: 2
- Exercise: 4

Program Description:
Design and write a program that converts 60 miles to kilometres. One mile equals 1.60935
kilometres.

Problem Inputs:
- Miles: Float (Decimal)

Problem Outputs:
- Kilometres: Float (Decimal)

Algorithm:
- Take Miles as input from user
- Calculate Kilometres using the following formulat
    Kilometres = Miles * 1.60935
- Return Kilometres

Other Information:
- N/A

Sample Inputs/Outputs:
- miles_to_kilometers(35): 1.6666666666666667
- miles_to_kilometers(32): 0.0
- miles_to_kilometers(98.6): 37.0
- miles_to_kilometers(212): 100.0
"""

def miles_to_kilometers(miles):
    KILOMETRES_PER_MILE = 1.60935
    kilometres = KILOMETRES_PER_MILE * miles
    return kilometres

if __name__ == "__main__":
    miles = float(input("Enter miles: "))
    kilometres = miles_to_kilometers(miles)
    print(kilometres)
