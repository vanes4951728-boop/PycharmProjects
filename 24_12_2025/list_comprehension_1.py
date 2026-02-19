# list comprehension-генератор списка
#новый_список = [операция/элемент for «элемент списка» in «список» if «условие»]
#новый_список = [операция/элемент for «элемент списка» in «список»]

# list comprehension-генератор списка
#новый_список = [операция/элемент for «элемент списка» in «список» if «условие»]
#новый_список = [операция/элемент for «элемент списка» in «список»]

# получение списка
a=['-']*5
print(a)
a1=[0]*5
print(a1)

#новый_список = [операция/элемент for «элемент списка» in «список»]
l1=[i**2 for i in range(6)]
print(l1)
# -------------
# Два способа создать список
# 1
# создать пустой список
list1=[]
for i in range(6):
    i**=2
    list1.append(i)
print(list1)
# ***
# 2 способ
l2=[i**2 for i in range(6)]
print(l2)
# -------------------\
# Генерация списка из строчных элементов
ls=[i*2 for i in ['a','ac','abc']]
print(ls)
#-------------------------------------------
# Новый_список = [операция/элемент for "элемент списка in "список" if "условие"
l3=[ i+j for i in [1,4,5] for j in [0,2,3]if i+j<7]
print(l3)
l4=[ i+j for i in [1,4,5] for j in range(6) if i+j<7]
print(l4)
l5=[ i+j for i in [1,4,5] for j in [0,2,3]]
print(l5)
# Создать список из чётных чисел
le=[i for i in range(10) if i%2==0]
print(le)
#----------------------------------------------------------------------
print('abcdf')
print(list('abcdf'))
print([i*2 for i in list('abcdf')])
#-------------------------------------------------------
from random import randint
a0=[randint(1,9) for i in range(5)]
print(a0)
# --------------------
# string_list=[input('Введите число: ') for i in range(int(input("Сколько раз ввести число?->")))]
# print(string_list)
# -------------------
# Два способа создать список
#1
list_0=[]
for i in range(10):
    if i%2==0:
        list_0.append(i**2)
print(list_0)
#2
list_1=[i**2 for i in range(10) if i%2!=0]
print(list_1)
