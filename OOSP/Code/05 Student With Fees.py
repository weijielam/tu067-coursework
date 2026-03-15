class Student:
    # Attributes
    name = ""
    fees = 0

    # Definitions
    def __init__(self, name_in = None, fees_in = None):
        if name_in is not None:
            self.name = name_in

        if fees_in is not None and fees_in > 0:
            self.fees = fees_in
        else:
            self.fees = 50000

    def pay_fees(self, amount):
        self.fees = self.fees - amount
    
    def print_details(self):
        print("Student name:", self.name)
        print("Student fees:", self.fees)



student = Student("Shóna", 10000)
student.print_details()
print("")
student.pay_fees(1000)
student.print_details()
