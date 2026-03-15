class Car:
    # Class variable
    number_of_cars_sold = 0

    def __init__(self):
        self.make = ""
        self.colour = ""
        self.model = ""
        self.engine_cc = 0
        Car.number_of_cars_sold += 1

car1 = Car()
car2 = Car()
car3 = Car()
car4 = Car()


print(Car.number_of_cars_sold)
print(car3.number_of_cars_sold)
print(car4.number_of_cars_sold)