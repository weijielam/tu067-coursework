class Car:
    def __init__(self, make_in):
        self.make = make_in
        self.cc = 1600

    def print_car(self):
        print("Make:", self.make)
        print("CC:", self.cc)

class Driver:
    def __init__(self, name_in):
        self.name = name_in
        self.age = 30

    def print_driver(self):
        print("Driver Name:", self.name)
        print("Age:", self.age)

class RaceCar(Car, Driver):
    def __init__(self, make_in, name_in):
        Car.__init__(self, make_in)         # Explicitly call Car's __init__
        Driver.__init__(self, name_in)      # Explicitly call Driver's __init__
        self.races_won = 10

    def print(self):
        Car.print_car(self)
        Driver.print_driver(self)
        print("Races Won:", self.races_won)

race_car = RaceCar("Toyota", "Shóna")
race_car.print()
