"""
Submission Info:
- Student ID: x00231125
- Name: Wei Jie Lam
- Lab: 6
- Exercise: 1

Program Description: 
Design and develop a program which adds the up the numbers between 50 and 100. Use a
while loop

Problem Inputs:
- Floor : Integer
- Ceiling : Integer

Problem Outputs:
- Sum: Integer

Algorithm (pseudocode):
    sum=0
    for (i=floor; i <= ceiling; i++) {
        sum += sum + i 
    }
    return sum

Other Information:
- I'm interpretting "between" as inclusive, i.e. between 50 and 100 includes the numbers 50 and 100

Sample Inputs/Outputs:
- total_sum_of_numbers_between(50,100): 3825
- total_sum_of_numbers_between(1, 100): 5050

"""

def total_sum_of_numbers_between(floor, ceiling):
    total = 0
    current_number = floor
    while (current_number <= ceiling):
        total += current_number
        current_number += 1
    return total
    
if __name__ == "__main__":
    floor = int(input("Enter floor: "))
    ceiling = int(input("Enter ceiling: "))

    result = total_sum_of_numbers_between(floor, ceiling)
    print(result)
