
class Car:
    # Attributes
    make = 'Unknown'
    model = 'Unknown'
    engine_cc = 0.0
    colour = "Black"

mercedes = Car()
print(mercedes)
print("-------------------------------")
print("Before adding attributes")
print("-------------------------------")
print(mercedes.make)
print(mercedes.model)
print(mercedes.engine_cc)
print(mercedes.colour)
print("-------------------------------")
print("")

mercedes.make = 'Mercedes'
mercedes.model = 'C-Class'
mercedes.engine_cc = 1600
mercedes.colour = "Red"

print("-------------------------------")
print("After adding attributes")
print("-------------------------------")
print(mercedes.make)
print(mercedes.model)
print(mercedes.engine_cc)
print(mercedes.colour)
print("-------------------------------")