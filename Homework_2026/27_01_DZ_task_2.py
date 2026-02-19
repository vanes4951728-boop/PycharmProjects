import math

class Circle:
    def __init__(self, radius):
        self.radius = radius
    def area(self):
        return math.pi * (self.radius ** 2)

    def perimeter(self):
        return 2 * math.pi * self.radius

circle1 = Circle(5)
print(f"Радиус круга: {circle1.radius}")
print(f"Площадь круга: {circle1.area():.2f}")
print(f"Периметр круга: {circle1.perimeter():.2f}")