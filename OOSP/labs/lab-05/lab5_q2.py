# Submission Info:
# Software Development Principles
# - Student ID: x00231125
# - Name: Wei Jie Lam
# - Lab: 5
# - Question: 2
#
# Create a class called PrintCard with the following attributes:
#   accountNumber
#   password
#   numberOfCredits
# Create a print definition in the PrintCard class to print the attributes (excluding password)
# Test the class, by creating one instance of the PrintCard class. Set all attribute values and
# then using the class print definition, print out the PrintCard details

class PrintCard():
    # Initialisation method
    def __init__(self, accountNumber, password, numberOfCredits):
        self.__accountNumber = accountNumber
        self.__password = password
        self.__numberOfCredits = numberOfCredits

    # Print method, excluding password
    def print(self):
        print(f"accountNumber: {self.__accountNumber}")
        print(f"numberOfCredits: {self.__numberOfCredits}")
        
    # Getter and Setter Methods
    def get_accountNumber(self):
        return self.__accountNumber
    
    def get_password(self):
        return self.__password
    
    def get_numberOfCredits(self):
        return self.__numberOfCredits
    
    def set_accountNumber(self, accountNumber):
        self.__accountNumber = accountNumber
    
    def set_password(self, password):
        self.__password = password
    
    def set_numberOfCredits(self, numberOfCredits):
        self.__numberOfCredits = numberOfCredits
        
if __name__ == "__main__":
    printcard = PrintCard(1, "SecurePassword1!", 90)
    printcard.print()