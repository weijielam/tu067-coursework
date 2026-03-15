class Car:
    def __init__(self):
        self.make = ""
        self.model = ""
        self.engine_cc = 0

    def print(self):
        print(f"Make: {self.make}")
        print(f"Model: {self.model}")
        print(f"Engine: {self.engine_cc}")


class RaceCar(Car):
    def __init__(self):
        super().__init__()    # Initialise base class (Car) attributes
        self.races_won =  0   # Initialize RaceCar specific attribute

    def print(self):
        print(f"Make: {self.make}")
        print(f"Model: {self.model}")
        print(f"Engine: {self.engine_cc}")
        print(f"Races Won: {self.races_won}")


car = Car()
car.make = "Honda"
car.print()

print("")

race_car = RaceCar()
race_car.make = "Toyota"
race_car.engine_cc = 100
race_car.print()
