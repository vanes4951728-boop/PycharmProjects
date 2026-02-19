# Возведение числа в степень
#1 простой способ
# **
print(2**3)

# 2 pow()
print(pow(2,3))
# 3
# цикл
# number=2
# pow_number=1
# for exp in range(6):
#     print(f'{number} в степени {exp} равно {pow_number} ')
#     pow_number*=number

n=int(input('Введите число: '))
p=int(input('Введите степень: '))
pow_number=1
for exp in  range(p+1):
    if exp==p:
        print(f'{n} в степени {exp} равно {pow_number} ')
    pow_number*=n

# Задача
# Написать программу, которая запрашивает число и степень
number=int(input('Введите число: '))
p=int(input('Введите степень: '))
x=1
for exp in range(p):
    x*=number
print(f'Число {number} в степени {p} равно {x}')