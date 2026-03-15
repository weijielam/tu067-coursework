from car_a_car import Car

class RaceCar(Car):
    races_won = 0

    def __init__(self):
        super().__init__()    # Initialise base class (Car) attributes
        self.races_won =  0   # Initialize RaceCar specific attribute

    def print(self):
        print(f"Make: {self.make}")
        print(f"Model: {self.model}")
        print(f"Engine: {self.engine_cc}")
        print(f"Races Won: {self.races_won}")
