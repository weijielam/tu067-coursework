# Submission Info:
# Software Development Principles
# - Student ID: x00231125
# - Name: Wei Jie Lam
# - Lab: 3
# - Question: 2
#
# Create a definition that prints a random number to the screen between 0-100. 
# Create a loop that calls the definition 10 times.

import random

LOOP_ITERATIONS = 10
RANDOM_NUMBER_FLOOR = 0
RANDOM_NUMBER_CEILING = 100

# Generates a integer number between two numbers 
def generate_random_number(floor, ceiling):
    return random.randint(floor, ceiling)

# Generates x amount of random number between two numbers and return it as a 1D array
def generate_random_numbers(amount, floor, ceiling):    
    return [(generate_random_number(floor, ceiling)) for i in range(amount)]

if __name__ == "__main__":
    # Function calls the generate_random_number() function 10 times
    number_list = generate_random_numbers(LOOP_ITERATIONS, RANDOM_NUMBER_FLOOR, RANDOM_NUMBER_CEILING)
    for number in number_list:
        print(number)