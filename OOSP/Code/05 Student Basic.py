class Student:
    # Attributes
    name = "not set"
    fees = 0

    # Definitions
    def __init__(self, name_in = None, fees_in = None):
        if name_in is not None:
            self.name = name_in

        if fees_in is not None and fees_in > 0:
            self.fees = fees_in
        else:
            self.fees = 50000
    
    def print_details(self):
        print("Student name:", self.name)
        print("Student fees:", self.fees)



student = Student("Shóna", 1000)
bob = Student("Bob")
tim = Student()

student.print_details()
print("")
bob.print_details()
print("")
tim.print_details()