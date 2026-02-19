from random import random,seed

# random()-возвращает случайное число в промежутке от 6.0 до 1.0
# 0.0<=x<=1.0
for i in range(5):
    print(random())

# seed()- настройка генератора последовательности (по умолчанию системное время)

print()
seed(0)
for i in range(5):
    print(random())

print()
print(random())
seed(10)
print(random())
seed(10)
print(random())
seed()


import random as rand
print(rand.randrange(10))
print(rand.randrange(10))


# от 2 да 8 (не включая 8)
print(rand.randrange(2,8))
# от 1 до 5 с шагом 2 (не включая 5)
print(rand.randrange(1,5,2))

# 0<=N<=10
print(rand.randint(0,10))

for i in range(10):
    # seed(6)
    print(rand.randint(1,10),end=' ')

from random import choice,choices,sample

# choice()- случайный элемент не пустой последовательности
lst=[1,2,3,4,5,6,7,8,9,10]
print()
print('**************************')

print(choice(lst))

print(choices(lst)) # по умолчанию один элемент
print(sample(lst,5))
#-----------------------------------------
elements=['Обычный',"Драгоценный","Редкий"]
chances=[.85,.1,.05]
print(choices(elements,k=2))

print(choices(elements,weights=chances))


print(rand.sample(lst,k=7))

