
class Car:
    # Attributes
    make = 'Unknown'
    model = 'Unknown'
    engine_cc = 0.0
    
    # Definitions
    def my_print(self):
        print("*******************************************")
        print("*               Car Details               *")
        print("*******************************************")
        print("Car Make:\t\t\t",self.make)
        print("Car Model:\t\t\t",self.model)
        print("Car Engine CC:\t\t",self.engine_cc)


mercedes = Car()

mercedes.make = 'Mercedes'
mercedes.model = 'C-Class'
mercedes.engine_cc = 1600

mercedes.my_print()