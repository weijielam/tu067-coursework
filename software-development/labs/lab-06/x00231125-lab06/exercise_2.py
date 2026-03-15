"""
Submission Info:
- Student ID: x00231125
- Name: Wei Jie Lam
- Lab: 6
- Exercise: 2

Program Description: 
Design and develop a program that allows a user to type in 5 floating point numbers using a
while loop. Read in each of the numbers and sum them up inside the loop. Calculate and
print the average outside the loop.

"""
INPUT_LIMIT = 5

def input_floating_point_numbers():
    count = 0
    total_sum = 0
    while (count < 5):
        total_sum += float(input("Enter floating point number {0}: ".format((count+1))))
        count += 1
        print("total_sum: {}".format(total_sum))
    return total_sum

def average(total_sum, input_limit):
    return (total_sum/input_limit)


if __name__ == "__main__":
    total_sum = input_floating_point_numbers()
    average = average(total_sum, INPUT_LIMIT)
    print(average)
