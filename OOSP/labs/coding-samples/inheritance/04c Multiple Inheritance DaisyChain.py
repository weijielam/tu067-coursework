class Car:
    def drive(self):
        print("Car is driving")

class Driver(Car):
    def drive(self):
        super().drive()  # Calls Car's drive method
        print("Driver is driving")

class RaceCar(Driver):
    def drive(self):
        super().drive()  # Calls Driver's drive method, which calls Car's drive method
        print("RaceCar is driving")

race_car = RaceCar()
race_car.drive()
