class Number:
    # Private Class Variable
    __number = 30

    @classmethod
    def get_number(cls):
        return cls.__number

    @classmethod
    def set_number(cls, number_in):
        cls.__number = number_in
        return cls.__number

print(Number.get_number())
print(Number.set_number(31))