class Robot:
    name = ""
    number_of_legs = 0

    def __init__(self, name_in=None, number_of_legs_in=None):
        if name_in is not None:
            self.name = name_in
        else:
            self.name = "Not Set"

        if number_of_legs_in is not None:
            if number_of_legs_in > 0:
                self.number_of_legs = number_of_legs_in
            else:
                self.number_of_legs = 0
        else:
            self.number_of_legs = 0

name_robot = input("Please enter Robot name: ")
number_of_legs_robot = int(input("Please enter number of legs: "))

robot = Robot(name_robot, number_of_legs_robot)
bob = Robot(name_robot)

print(robot.name)
print(robot.number_of_legs)

print("")

print(bob.name)
print(bob.number_of_legs)
