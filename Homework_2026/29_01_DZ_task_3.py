class Figure:
    def __init__(self):
        pass

    def get_area(self):
        return 0

class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def get_area(self):
        return self.width * self.height

    def show(self):
        print(f"Прямоугольник: {self.width} x {self.height}")

class Circle:
    def __init__(self, radius):
        self.radius = radius

    def get_area(self):
        import math
        return math.pi * self.radius ** 2

    def show(self):
        print(f"Круг с радиусом: {self.radius}")

class Triangle:
    def __init__(self, base, height):
        self.base = base
        self.height = height

    def get_area(self):
        return (self.base * self.height) / 2

    def show(self):
        print(f"Треугольник: основание {self.base}, высота {self.height}")

rect = Rectangle(5, 10)
circle = Circle(7)
triangle = Triangle(3, 4)

rect.show()
print(f"Площадь: {rect.get_area()}\n")

circle.show()
print(f"Площадь: {circle.get_area():.2f}\n")

triangle.show()
print(f"Площадь: {triangle.get_area()}\n")