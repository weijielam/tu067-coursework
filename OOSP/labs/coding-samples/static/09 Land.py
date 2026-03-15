class Land:
    __price_per_meter_squared = 50

    def __init__(self, width_in=0, length_in=0):
        self.width = width_in
        self.length = length_in

    def price(self):
        return Land.__price_per_meter_squared * self.width * self.length

    @classmethod
    def get_price_per_meter_squared(cls):
        return cls.__price_per_meter_squared

    @classmethod
    def set_price_of_land(cls, price):
        cls.__price_per_meter_squared = price


property1 = Land(10, 10)
property2 = Land(50, 50)

print(Land.get_price_per_meter_squared())
print("Price property 1:", property1.price())
print("Price property 2:", property2.price())

Land.set_price_of_land(100)
print(Land.get_price_per_meter_squared())
print("Price property 1:", property1.price())
print("Price property 2:", property2.price())