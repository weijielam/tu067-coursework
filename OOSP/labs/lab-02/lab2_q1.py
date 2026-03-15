# Submission Info:
# Software Development Principles
# - Student ID: x00231125
# - Name: Wei Jie Lam
# - Lab: 02
# - Question: 1
# 
# Write a Python program that askes the user for a person’s name. 
# Once entered this name is then added to a .txt file. 
# This is looped 5 times, and each time the information is appended to the .txt file.

if __name__ == "__main__":
    LOOP_ITERATIONS = 5
    TEXT_FILE_NAME = "names.txt"

    file = open(TEXT_FILE_NAME, "w")
    for i in range(LOOP_ITERATIONS):
        name = input(f"Enter in name {i+1}: ")
        file.write(f"{name}\n")