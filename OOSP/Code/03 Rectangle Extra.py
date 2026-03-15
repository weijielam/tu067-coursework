class Rectangle:
    width = 0
    length = 0

    def print_details(self):
        print("*******************************************")
        print("*            Rectangle Details            *")
        print("*******************************************")
        print("Rectangle Dimensions:", self.length, " x " , self.width)
    
    def print_area(self):
        area = self.width * self.length
        print("Rectangle Area:", area)
        print("\n")

rectangle1 = Rectangle()
rectangle2 = Rectangle()

rectangle1.width = 5
rectangle1.length = 10

rectangle2.width = 9
rectangle2.length = 20

rectangle1.print_details()
rectangle1.print_area()

rectangle2.print_details()
rectangle2.print_area()