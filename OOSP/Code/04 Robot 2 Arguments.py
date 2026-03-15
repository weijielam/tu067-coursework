class Robot:
    # Class variables
    name = ""
    number_of_legs = 0

    def __init__(self, name_in, number_of_legs_in):
        # Assigning instance variables
        self.name = name_in
        self.number_of_legs = number_of_legs_in

# Providing arguments when creating the instance
c3po = Robot("C-3PO", 2)

print("Name:", c3po.name)
print("Number of legs:", c3po.number_of_legs)