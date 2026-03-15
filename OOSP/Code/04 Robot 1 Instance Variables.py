class Robot:
    number_of_legs = 0 # Class variable

    def __init__(self):
       self.number_of_legs = 2 # Instance variable (self)

c3po = Robot()
print("C-3PO number of legs:", c3po.number_of_legs)

bob = Robot()
print("Bob's legs:", bob.number_of_legs)