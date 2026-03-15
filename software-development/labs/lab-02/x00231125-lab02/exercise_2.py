"""
Submission Info:
- Student ID: x00231125
- Name: Wei Jie Lam
- Lab: 2
- Exercise: 2

Program Description:
Design and write a program that assigns the length and width of a rectangular yard and the
length and width of a rectangular house situated in the yard.

Your program should compute the time required to cut the grass in the yard at the rate of 2
square meters per second

Problem Inputs:
- Length: Float (Decimal)
- Width: Float (Decimal)

Problem Outputs:
- Time (in seconds): Float (Decimal)

Algorithm:
- Take length and width as inputs from user
- Calculate the Time (in seconds) it will take to cut the area with the following formula: 
    Rate = 2 sq meters per second
    Time = (length * width) meters / Rate
- Return Time value

Other Information:
- N/A

Sample Inputs/Outputs:
- time_to_cut_grass(0, 0): 0.0
- time_to_cut_grass(2, 1): 1.0
- time_to_cut_grass(60, 2): 60.0
- time_to_cut_grass(5, 77): 192.5
"""

def time_to_cut_grass(length, width):
    RATE = 2
    time = (length * width) / RATE
    return time

if __name__ == "__main__":
    length = float(input("Enter length of yard: "))
    width = float(input("Enter length of width: "))
    print(time_to_cut_grass(length, width))