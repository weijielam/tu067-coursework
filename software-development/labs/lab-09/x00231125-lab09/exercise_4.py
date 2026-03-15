# Submission Info:
# - Student ID: x00231125
# - Name: Wei Jie Lam
# - Lab: 9
# - Exercise: 4

# Program Description: 
# Use the code from the lecture notes for the lotto program, add to this to ensure that no random
# number are repeated in the list, and the any number a user enters is not repeated in the list.

import random

lotto_numbers = []
user_numbers = []
correct_guesses = 0

for _ in range(6):
    while True:
        number = random.randint(1, 10)
        if number not in lotto_numbers:
            lotto_numbers.append(number)
            break

for number in range(6):
    while True:
        input_number = int(input(f"Input lotto number {number+1}: "))
        if input_number not in user_numbers and 1 <= input_number <= 10:
            user_numbers.append(input_number)
            break
        elif input_number in user_numbers:
            print("Number already entered.")
        else:
            print("Invalid number. Please enter a number between 1 and 10.")

for user_number in user_numbers:
    for lotto_number in lotto_numbers:
        if user_number == lotto_number:
            correct_guesses += 1

print(f"\nLotto numbers: {lotto_numbers}")
print(f"Your numbers : {user_numbers}")
print(f"Correct guesses : {correct_guesses}")