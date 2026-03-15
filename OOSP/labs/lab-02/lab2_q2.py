# Submission Info:
# Software Development Principles
# - Student ID: x00231125
# - Name: Wei Jie Lam
# - Lab: 2
# - Question: 2
#
# Allow the user to enter a name to be searched (you must assume it is case sensitive). The
# program should then open the .txt file from Q1, and return a prompt if the name was in the
# file.
# (Hint: use split to split the data into a 1D list, using new line. Then search the list)

if __name__ == "__main__":
    TEXT_FILE_NAME = "names.txt"

    # Take name input from user
    name = input(f"Enter in name to search in {TEXT_FILE_NAME}: ")
    name_list = []

    # Open file and parse names
    with open(TEXT_FILE_NAME, "r") as file:
        # Strip newline character
        name_list = [line.strip("\n") for line in file]

    # Name search
    if name in name_list:
        print(f"{name} is in {TEXT_FILE_NAME}")
    else:
        print(f"{name} is not in {TEXT_FILE_NAME}")
