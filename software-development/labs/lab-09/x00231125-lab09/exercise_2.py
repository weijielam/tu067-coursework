"""
Submission Info:
- Student ID: x00231125
- Name: Wei Jie Lam
- Lab: 9
- Exercise: 2

Program Description: 
Write a Python script to take in 5 numbers and store them in a list. Separately go through the list
and add 1 to each number. Print out the list to test that each number has been incremented by 1.

Problem Inputs:
- Numbers: Float

Problem Outputs:
- List of Numbers incremented

Algorithm:
- For loop to take in 5 numbers from user
- Each iteration, append number to list
- For loop to cycle through each number in list and increment by 1
- Print numbers in list

Sample Inputs/Outputs:
[1,2,3,4,5] => [2,3,4,5,6]

"""

if __name__ == "__main__":
    AMOUNT_OF_NUMBERS = 5
    numbers = []

    print("Enter 5 numbers:")
    for i in range(AMOUNT_OF_NUMBERS):
        num = int(input("Number {}: ".format(i+1)))
        numbers.append(num)

    for i in range(len(numbers)):
        numbers[i] += 1

    print("List after increment:")
    print(numbers)
    