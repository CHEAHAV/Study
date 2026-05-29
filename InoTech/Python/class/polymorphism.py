class Shape:
    def area(self):
        raise NotImplementedError("Subclass must implement area()")
    
    def perimeter(self):
        raise NotImplementedError("Subclass must implement perimenter")
    
class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height
    def area(self):
        return self.width * self.height
    def perimeter(self):
        return 2 * (self.width + self.height)
    
class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius
    
    def area (self):
        return 3.14159 * self.radius ** 2
    
    def perimeter(self):
        return 2 * 3.14 * self.radius
shapes = [Rectangle(4,5),Circle(3),Rectangle(2,7)]

for shape in shapes:
    print(f"Area:{shape.area():.2f}, Perimeter : {shape.perimeter():.2f}")