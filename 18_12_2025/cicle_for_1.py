# 1
# импортирование библиотеки в файл
# import random

# 2
# импортирование конкретной функции из библиотеки
# from random import randint

# 1
import random

print(random.randint(0,9)) #любое число от 0 до 9, включая 0 и 9
# 2
from random import randint
print(randint(0,9))

found=None
word='Hello World'

for i in word:
    if i=='W':
        found=True
        break
    else:
        found=False
print(found)

for i in range(4):
    print('внутри цикла--',i)
print('снаружи цикла--',i) #снаружи цикла выводится последняя итерация

for i in range(1,10):
    print(i,'-квадрат=',i**2)

# -------------
s=0
for i in range(10,51): #числа в интервале от 10 до 51, не включая 51
    # s=s+i
    s+=i        # cуммирование каждого последующего числа с суммой предыдущих чисел
print(s)
# ---------------
# Факториал
# 3!=1*2*3
# pr=1
# for i in range(1,5): #факториал 4
#     pr*=i
# print(pr)
# ------------------
# n=int(input())
# pr=1
# for i in range(1,n+1): #факториал n числа
#     pr*=i
# print(pr)
# --------------
# word=input("Введите слово-> ")
# number=int(input("Сколько раз слово повторить: "))
# for i in range(number):
#     print(word)

# ---------------------
from  random import randint
s=0
for i in range(5):
    a=randint(1,20)
    s+=a
    print(a, end=' ')
print()
print(s)