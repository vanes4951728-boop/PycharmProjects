#импорт модуля
# import math

#импорт конкретной функции
# from math import sqrt
#импорт всех функций из модуля, *-знак распаковки
# from math import *
#присвоение псевдонима модулю

import math as m
print(dir(m))
for name in dir(m):
    print(name,end='\t')
    print('\t',name)

# m.sin()
# # m.cos()
# # m.tan()
# # m.asin()
# # m.acos()
# # m.atan()
# # m.pi
# # m.radians()
# # m.degrees()


from math import pi,radians,degrees,sin,cos,tan,asin
print()
ad=90
ar=radians(ad)
print(ar)
ad=degrees(ar)
print(ad)

print(ad==90.)
print(ar==pi/2)

print(sin(ar))

print(sin(ar)/cos(ar)==tan(ar))
print(asin(sin(ar))==ar)

# m.sinh()
# m.cosh()
# m.tanh()
#
# m.asinh()
# m.atanh()

# число эйлера
# m.e
# m.exp(x)
# m.log(x)

# по основанию 10
# m.log10(x)
# m.log2()
# m.pow()
#------------------------------------
from math import e,exp,log
print(pow(e,1)==exp(log(e)))
# print(log(2))
print(pow(2,2)==2*log(2))
# print(exp(0))
print(log(e,e)==exp(0))
#----------------------------------------

# округление числа до ближайшего наибольшего целого
# m.ceil()
# окркугление числа до ближайшего наименьшего целого
# m.floor()
# отбрасывает все числа после запятой и оставляет тольку целую часть
# m.trunc()
# принимает в качестве аргумента неотрицательные числа и возвращает факториал числа
# m.factorial()
# гипотенуза-принимает значения катетов в виде аргументов
# m.hypot(x,y)
#-----------------------------------------------------------------
# # round()
# print('округление',round(5,615,2))
from math import ceil,floor,trunc,factorial,hypot
a=6
b=8
print(hypot(a,b)==m.sqrt(pow(a,2)+pow(b,2)))
print(factorial(5)==120)
#-----------------------------------------------------------
x=1.4
y=2.6

print(floor(x),floor(y),round(x),round(y))
print(floor(-x),floor(-y))

print(ceil(x),ceil(y))

print(ceil(-x),ceil(-y))

print(trunc(x),trunc(y))

print(trunc(-x),trunc(-y))

print(round(-x),round(-y))