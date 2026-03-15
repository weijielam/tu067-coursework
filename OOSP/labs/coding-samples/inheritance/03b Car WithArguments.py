class Car:
    def __init__(self, make_in, model_in, engine_cc_in):
        self.make = make_in
        self.model = model_in
        self.engine_cc = engine_cc_in

    def print(self):
        print(f"Make: {self.make}")
        print(f"Model: {self.model}")
        print(f"Engine: {self.engine_cc}")


class RaceCar(Car):
    def __init__(self, make_in, model_in, engine_cc_in):
        # super().__init__() # Won't work - needs arguments
        super().__init__(make_in, model_in, engine_cc_in)
        self.races_won =  0

    def print(self):
        super().print()
        print(f"Races Won: {self.races_won}")


race_car = RaceCar("Mini", "Cooper", 1000)
race_car.print()
