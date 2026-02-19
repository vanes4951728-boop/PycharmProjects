from random import *
seed(10)
print(random())
seed(10)
print(random())
seed()

lst=[2,5,7,9,13]

# перемешивает в случайном порядке элементы списка
shuffle(lst)
print(lst)

# Для значений с плавающей точкой
print(uniform(10.5,20.5))

print(triangular(10.5,20.5,13.5))