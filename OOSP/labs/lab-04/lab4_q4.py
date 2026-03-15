# Submission Info:
# Software Development Principles
# - Student ID: x00231125
# - Name: Wei Jie Lam
# - Lab: 3
# - Question: 4
#
# Create a definition called “list_contains” that has two required arguments. 
# The definition should check if the value is in the list more than once. 
# The first argument is a 1Dlist, and the second argument is a value to be checked. 
# If it is the definition should return true, otherwise return false

# Count amount of times value is in list passed in, then return true if more than 1 
def list_contains(list, value):
    return list.count(value) > 1
    
if __name__ == "__main__":
    list_01 = [0,1]
    list_02 = [0,1,1]
    print(list_contains(list_01, 1))
    print(list_contains(list_02, 1))