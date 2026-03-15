class Car:
    make = "Class Make"
    model = "Class Model"
    engine_cc = 100

    def __init__(self):
        self.make = "Instance Make"
        self.model = "Instance Model"
        self.engine_cc = 10

    def print(self):
        print(f"Make: {self.make}")
        print(f"Model: {self.model}")
        print(f"Engine: {self.engine_cc}")


class RaceCar(Car):
    def __init__(self):
        super().__init__()    # Initialise base class (Car) attributes - comment this out to see fallback to class variables
        self.races_won =  0   # Initialize RaceCar specific attribute

    def print(self):
        print(f"Make: {self.make}")
        print(f"Model: {self.model}")
        print(f"Engine: {self.engine_cc}")
        print(f"Races Won: {self.races_won}")


car = Car()
car.print()

print("")

race_car = RaceCar()
race_car.print()
