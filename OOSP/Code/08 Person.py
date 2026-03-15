class Person:
    name = ""
    __age = 0

    def __init__(self, name_in, age_in):
        self.name = name_in
        self.__age = age_in

    def get_age(self):
        return self.__age

    def set_age(self, age_in):
        if age_in >= 0 and age_in <= 120:
            self.__age = age_in
    
    def print_details(self):
        print("Name:", self.name)
        print("Age:", self.__age)


shona = Person("Shóna Nunez", 30)
shona.name = "Ms. Shóna Nunez"
shona.set_age(31)
shona.print_details()

print("-----------------------")

print(shona.name)
print(shona.get_age())
