# Parent Class
class Polygon:
    def __init__(self):
        pass

    def area(self):
        pass


# Child Class - Rectangle
class Rectangle(Polygon):
    def __init__(self, length, breadth):
        self.__length = length      # Encapsulation (private variable)
        self.__breadth = breadth

    def area(self):
        return self.__length * self.__breadth


# Child Class - Square
class Square(Polygon):
    def __init__(self, side):
        self.__side = side          # Encapsulation (private variable)

    def area(self):
        return self.__side * self.__side


# Main Program
print("Polygon Area Calculator")

rect = Rectangle(10, 5)
sq = Square(4)

print("Area of Rectangle:", rect.area())
print("Area of Square:", sq.area())