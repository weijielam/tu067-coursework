from decimal import Decimal
"""
Submission Info:
- Student ID: x00231125
- Name: Wei Jie Lam
- Lab: 3
- Exercise: 3

Program Description:
A user has to change their password to a system since it has expired. Design & develop a program 
that allows a user to type in a password and a confirmation of the new password. Print an error 
message if the confirmed password if different from the first one entered, otherwise print a message 
to indicate success. 

Problem Inputs:
- New Password: String
- New Password Confirmation: String

Problem Outputs:
- Confirmation Status: Boolean (True if passwords are the same, False if passwords are different)

Algorithm:
- Take New Password as input
- Take New Password Confirmation as input
- Compare New Password and New Password Confirmation
- If New Password == New Password Confirmation : Return true
- Else : Return false

Sample Inputs/Outputs:
confirmation_status("Password01!", "Password01!") : true
"""

def confirmation_status(new_password, new_password_confirmation):
    if new_password == new_password_confirmation:
        return True
    else:
        return False

if __name__ == "__main__":
    new_password= str(input("Enter new password: "))
    new_password_confirmation = str(input("Confirm new password: "))
    if (confirmation_status(new_password, new_password_confirmation)) == True:
        print("Success!")
    else:
        print("Error")
    