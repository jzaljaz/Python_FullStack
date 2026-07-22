from abc import ABC,abstractmethod
class Shape(ABC):

    @abstractmethod
    def area(self):
        pass
    @abstractmethod
    def perimeter(self):
        pass
class Rectangle(Shape):
    def __init__(self):
        self.length=int(input("Enter the length:::"))
        self.breadth=int(input("Enter the breadth:::"))
    def area(self):
        print("Area of rectangle is",(self.length*self.breadth))
    def perimeter(self):
        print("Area of rectangle is",2 * (self.length + self.breadth))
r=Rectangle()
r.area()
r.perimeter()

