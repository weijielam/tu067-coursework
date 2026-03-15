# Submission Info:
# Software Development Principles
# - Student ID: x00231125
# - Name: Wei Jie Lam
# - Lab: 3
# - Question: 3
#
# Create a definition that prints all of the odd numbers between 0 and the limit, which is a number passed in as an argument to the definition. 
# The user inputs the limit. The definition is then called, and the limit is passed in as an argument.

FLOOR = 0

# Generates a 1D array containing odd numbers between a floor and ceiling input
def generate_odd_numbers(floor, ceiling):
    return [number for number in range(floor, ceiling + 1) if number % 2 != 0]

if __name__ == "__main__":
    ceiling = int(input("Please enter the limit: ")) 
    print(generate_odd_numbers(FLOOR, ceiling))