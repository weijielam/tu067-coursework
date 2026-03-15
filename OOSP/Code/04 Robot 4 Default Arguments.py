class Robot:
    # Class variables
    name = ""
    number_of_legs = 0

    def __init__(self, name_in=None, number_of_legs_in=None):
        if name_in is not None:
            self.name = name_in
        else:
            self.name = "Not Set"

        if number_of_legs_in is not None:
            self.number_of_legs = number_of_legs_in
        else:
            self.number_of_legs = 0

c3po = Robot(name_in="C-3PO")
print("Name:", c3po.name)
print("Number of legs:", c3po.number_of_legs)

print("")

bb8 = Robot(number_of_legs_in=1)
print("Name:", bb8.name)
print("Number of legs:", bb8.number_of_legs)

print("")

bob = Robot()
print(bob.name)
print(bob.number_of_legs)
