class MotorBike:
    # Attributes
    make = ""
    current_gear = 0

    # Definitions
    def __init__(self, make=None):
        if make is not None:
            self.make = make
        self.current_gear = 0

    def up_gear(self):
        if self.current_gear < 6:
            self.current_gear += 1
    
    def down_gear(self):
        if self.current_gear > 0:
            self.current_gear -= 1

    def print_details(self):
        print("Make:", self.make)
        print("Current Gear:", self.current_gear)
        print("-------------------------")

bike = MotorBike("Yamaha")
bike.print_details()

bike.up_gear()
bike.up_gear()
bike.print_details()

bike.down_gear()
bike.print_details()

print("\nLoop\n")

for i in range(50):
    bike.down_gear() # Loops X times but doesn't decrease past 0 because of the validation

bike.print_details()