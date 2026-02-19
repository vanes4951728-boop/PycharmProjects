def is_triangle(a, b, c):
    return a + b > c and a + c > b and b + c > a



def is_isosceles(a, b, c):
    return a == b or b == c or a == c



try:
    a = float(input("Введите длину первой стороны: "))
    b = float(input("Введите длину второй стороны: "))
    c = float(input("Введите длину третьей стороны: "))


    if is_triangle(a, b, c):

        if is_isosceles(a, b, c):
            print("Треугольник является равнобедренным")
        else:
            print("Треугольник не является равнобедренным")
    else:
        print("Треугольник с такими сторонами не существует")

except ValueError:
    print("Ошибка: введите числовые значения")

