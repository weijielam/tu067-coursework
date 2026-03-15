class Rectangle:
    width = 0
    length = 0

rectangle1 = Rectangle()
rectangle2 = Rectangle()

rectangle1.width = 5
rectangle1.length = 5

rectangle2.width = 3
rectangle2.length = 10

print("Rectangle 1:", rectangle1.length, "x", rectangle1.width)
print("Rectangle 2:", rectangle2.length, "x", rectangle2.width)

print("Rectangle 1 Area:", rectangle1.length * rectangle1.width)
print("Rectangle 2 Area:", rectangle2.length * rectangle2.width)