# Создайте класс Circle (окружность). Для данного
# класса реализуйте ряд перегруженных операторов:
# ■ Проверка на равенство радиусов двух окружностей
# (операция = =);
# ■ Сравнения длин двух окружностей (операции >, <,
# <=,>=);
# ■ Пропорциональное изменение размеров окружности,
# путем изменения ее радиуса (операции + - += -=)

class Circle:
    def __init__(self,radius):
        self.radius=radius

    def len_circle(self):
        return self.radius*2*3.14
    def __str__(self):
        return (f'Радиус: {self.radius}\n'
                f'Длина: {self.len_circle()}')
    # равенство
    def __eq__(self, other):
        return self.radius==other.radius
    # меньше чем
    def __lt__(self, other):
        return self.len_circle()<other.len_circle()
    # больше чем
    def __gt__(self, other):
        return self.len_circle()>other.len_circle()

    # больше равно чем
    # def __ge__(self, other):
    #     return self.len_circle()>=other.len_circle()
    # меньше равно чем
    # def __le__(self, other):
    #     return self.len_circle()<=other.len_circle()
    # сложение
    def __add__(self, num:int):
        return Circle(self.radius+num)
    def __sub__(self, num:int):
        return Circle(self.radius-num)

    # +=
    def __iadd__(self, num:int):
        self.radius+=num
        return self
    # -=
    def __isub__(self, num:int):
        self.radius+=num
        return self

cirq1=Circle(5)
cirq2=Circle(7)

print(cirq1)
print(cirq2)

if cirq1>cirq2:
    print('cirq1>cirq2')
elif cirq1<cirq2:
    print('cirq1<cirq2')
elif cirq1==cirq2:
    print('cirq1=cirq2')
result=cirq1+6
print(result)
cirq1+=5
print(cirq1)