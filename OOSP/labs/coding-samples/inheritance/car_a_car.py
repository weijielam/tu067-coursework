class Car:
    make = "Class Make"
    model = "Class Model"
    engine_cc = 100

    def __init__(self):
        self.make = "Instance Make"
        self.model = "Instance Model"
        self.engine_cc = 10

    def print(self):
        print(f"Make: {self.make}")
        print(f"Model: {self.model}")
        print(f"Engine: {self.engine_cc}")