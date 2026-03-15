"""
Submission Info:
- Student ID: x00231125
- Name: Wei Jie Lam
- Lab: 3
- Exercise: 2

Program Description:
Design and develop a program that determines the purchasing policy to be followed by employees. 
Policy is dictated by the cost of the item to be ordered. If an item to be purchased costs more than 
€5000 then the purchaser must go to tender (display a message), if the item costs between €500 and 
€5000 inclusive then the purchaser must get quotes from three different suppliers (display a 
message), otherwise the purchaser can just go ahead and order the item (display a message). The 
user should input the cost of the item and the program should indicate the policy to be followed

Problem Inputs:
- Cost: Float

Problem Outputs:
- Policy: String

Algorithm:
- Take Cost as input from user
- If Cost > 5000 : Policy = "Go to tender"
- Else If Cost >= 500 & <= 5000 : Policy = "Get quotes from three different suppliers
- Else : Policy = "Go ahead and order the item"
- Return Policy

Other Information:
- N/A

Sample Inputs/Outputs:
"""

def purchasing_policy(cost):
    if cost >= 0:
        if cost > 5000:
            return "Go to tender"
        elif cost >= 500 and cost <= 5000:
            return "Get quotes from three different suppliers"
        else:
            return "Go ahead and order the item"
    else:
        return "Cost is less than 0, technically you are making money??"

if __name__ == "__main__":
    cost = float(input("Enter cost of product: "))
    policy = purchasing_policy(cost)
    print(policy)
