# Submission Info:
# Software Development Principles
# - Student ID: x00231125
# - Name: Wei Jie Lam
# - Lab: 4
# - Question: 1
#
# Create a definition called “print_range” that has two arguments. The definition should print
# all numbers from the first argument up to and including the second argument. 

# Print all numbers between floor and ceiling, then return range as array
def print_range(floor, ceiling):
    array = []
    # Iterate through numbers between floor and ceiling, accounting for loop indexing
    for number in range(floor, ceiling+1):
        array.append(number)
        print(number)
    # Return array for testing validation
    return array

if __name__ == "__main__":
    print_range(0,5)