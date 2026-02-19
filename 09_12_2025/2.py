# задача: написать программу, которая по углу и размерам сторон четырехугольника
# определяет чем является четырехугольник

# a=int(input('Введите первую сторону четырехугольника: '))
# b=int(input('Введите вторую сторону четырехугольника: '))
#
# alfa=int(input('Введите угол: '))
#
#
# if a!=b and alfa==90:
#     print("Прямоугольник")
# elif a==b and alfa==90:
#     print('Квадрат')
# elif a!=b and alfa!=90:
#     print('Параллелограмм')
# else:
#     print("Трапеция")

# Задача: найти наибольшее число из 3-ех чисел.

number1=int(input("Введите первое число: "))
number2=int(input("Введите второе число: "))
number3=int(input("Введите третье число "))

largest_number=number1

if number2>number1:
    largest_number=number2

if  number3>largest_number:
    largest_number=number3

# print(f'Наибольшее число: {largest_number}')

if largest_number==number1:
        print(f'Наибольшее число первое: {largest_number}')
elif largest_number==number2:
        print(f'Наибольшее число второе: {largest_number}')
else:
        print(f'Наибольшее число третье: {largest_number}')