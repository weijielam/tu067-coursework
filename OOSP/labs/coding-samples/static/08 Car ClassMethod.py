class Car:
    # Private class variable
    __number_of_cars_sold = 0

    def __init__(self):
        self.make = ""
        self.__colour = "Black"     # Private instance variable
        self.model = ""
        self.engine_cc = 0
        self.increment_cars_sold()

    def get_colour(self):
        return self.__colour

    @classmethod
    def increment_cars_sold(cls):
        cls.__number_of_cars_sold += 1

    @classmethod
    def get_number_of_cars_sold(cls):
        return cls.__number_of_cars_sold

    @staticmethod
    def miles_to_km(miles):
        return miles * 1.60934

car1 = Car()
car2 = Car()
car3 = Car()
car4 = Car()

print(car1.get_colour()) # Instance method
print(Car.get_number_of_cars_sold()) # Class method accesses the class variable
print(Car.miles_to_km(100)) # Static method, no class interaction