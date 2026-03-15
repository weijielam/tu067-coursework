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
        # super().__init__()    # This won't work commented out - it will crash
        self.races_won =  0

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
