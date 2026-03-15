class Car:
    make = "Generic Car"

    def print(self):
        print(f"Make: {self.make}")

class Driver:
    name = "Unknown Driver"

    def print(self):
        print(f"Driver: {self.name}")

class RaceCar(Car, Driver):
    def print(self):
        Car.print(self)  # Call Car's print method
        Driver.print(self)  # Call Driver's print method


race_car = RaceCar()
race_car.print()