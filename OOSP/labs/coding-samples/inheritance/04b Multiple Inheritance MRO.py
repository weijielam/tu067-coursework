class Car:
    def drive(self):
        print("Car is driving")

class Driver:
    def drive(self):
        print("Driver is driving")

class RaceCar(Car, Driver): # Try switching the order of classes
    def drive(self):
        super().drive()  # This calls the next method in the MRO

race_car = RaceCar()
race_car.drive()
print(RaceCar.__mro__)