# __init__
# __str__
# __repr__
# __bool__
# __len__
# __del__


# Математика
#
# Базовые мат методы
#
# __add__(self,other) Addition/сложение
# __sub__(self,other) Substruction/вычитание
# __mul__(self,other) Multiplication/умножение
# __truediv__(self,other) True Division/деление
# __floordiv__(self,other) Floor Division/ целочисленное
# __mod__(self,other) Modulo/остаток от деления
# __pow__(self,other)  Power/возведение в степень

# __iadd__(self,other) Сложение с присвоением
# __isub__(self,other) Вычитание с присвоением
# __imul__(self,other) Умножение с присвоением
# __itruediv__(self,other) Деление с присвоением
# __ifloordiv__(self,other) целочисленное деление с присвоением
# __imod__(self,other) остаток от деления с присвоением
# __ipow__(self,other) возведение в степень с присвоением

# __eq__(self,other) Равно
# __ne__(self,other) не равно
# __lt__(self,other) меньше чем
# __gt__(self,other) больше чем
# __le__(self,other)  меньше равно
# __ge__(self,other) больше равно
# --------------------------------------------
class Counter:
    def __init__(self,value):
        self.value=value
    def __repr__(self):
        return f'Counter({self.value})'
    def __add__(self, other):
        return Counter(self.value+other.value)

counter1=Counter(5)
counter2=Counter(16)
print(repr(counter1))
print(repr(counter2))
counter3=counter1+counter2
print(repr(counter3))
print(counter3.value)
# ------------------------
class CounterOne:
    def __init__(self,value):
        self.value=value
    def __repr__(self):
        return f'Counter({self.value})'
    def __add__(self, other):
        return Counter(self.value+other)
counter4=CounterOne(30)
counter5=counter4+5
print(repr(counter5))
class CounterTwo:
    def __init__(self, value):
        self.value = value

    def __repr__(self):
        return f'Counter({self.value})'
    def __add__(self, other):
        return self.value+other

counter6=CounterTwo(8)
counter7=counter6+7
print(counter7)
# ------------------
class BoolOne:
    def __init__(self,value):
        self.value=value

    def __bool__(self):
        return  self.value>0
def test_bool(object_class_bool):
    if object_class_bool:
        print(True)
    else:print(False)
bool1=BoolOne(-3)
test_bool(bool1)
bool2=BoolOne(7)
test_bool(bool2)
# -----------------------
class Number:
    def __init__(self, value):
        self.value = value
    def __gt__(self, other):
        return self.value>other.value
    def __lt__(self, other):
        return self.value<other.value

num1=Number(3)
num2=Number(6)
if num1>num2:
    print('num1>num2')
elif num1<num2:
    print('num1<num2')
else:
    print('num1=num2')
# ---------------
class Student:
    def __init__(self,name,surname,age):
        self.__name=name
        self.__surname=surname
        self.__age=age

    def __getitem__(self, item):
        if item=='Имя':
            return self.__name
        elif item=="Фамилия":
            return self.__surname
        elif item=="Возраст":
            return self.__age
        return None
student1=Student('Ivan',"Ivanov",20)
print(f'Имя: {student1['Имя']}')
print(f'Фамилия: {student1['Фамилия']}')
print(f'Возраст: {student1['Возраст']}')
print(f'Курс: {student1['Курс']}')


class Person:
    def __init__(self, name, surname, age):
        self.__name = name
        self.__surname = surname
        self.__age = age
    def __repr__(self):
        return f'Person(name={self.__name},surname={self.__surname},age={self.__age})'
    def __contains__(self, item):
        if item=='name' or item=='surname' or item=="age":
            return True
        return False

mary=Person('Мария',"Шарапова",21)
print(repr(mary))
print('name' in mary)
print('surname' in mary)
print('age' in mary)










