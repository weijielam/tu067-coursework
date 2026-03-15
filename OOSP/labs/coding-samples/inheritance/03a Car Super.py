class Car:
    def __init__(self):
        self.make = ""
        self.model = ""
        self.engine_cc = 10

    def print(self):
        print(f"Make: {self.make}")
        print(f"Model: {self.model}")
        print(f"Engine: {self.engine_cc}")


class RaceCar(Car):
    def __init__(self):
        super().__init__()    # Initialise base class (Car) attributes
        self.races_won =  0   # Initialize RaceCar specific attribute

    def print(self):
        super().print()
        print(f"Races Won: {self.races_won}")


car = Car()
car.make = "Honda"
car.print()

print("")

race_car = RaceCar()
race_car.make = "Toyota"
race_car.print()
