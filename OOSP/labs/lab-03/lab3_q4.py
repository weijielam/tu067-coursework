# Submission Info:
# Software Development Principles
# - Student ID: x00231125
# - Name: Wei Jie Lam
# - Lab: 3
# - Question: 4
#
# Create a definition that takes in two arguments, two strings. 
# The definition prints to the screen, the longer of the two strings. 
# The strings are entered by the user, then the two strings are passed in as arguments to the definition.

def compare_string_lengths(string_01, string_02):
    if(len(string_01) > len(string_02)): 
        return string_01
    elif(len(string_01) < len(string_02)): 
        return string_02
    else:
        return f'{string_01} and {string_02} are both the same length'
    
if __name__ == "__main__":
    string_01 = input("Please enter string 01: ")
    string_02 = input("Please enter string 02: ") 
    print(compare_string_lengths(string_01, string_02))