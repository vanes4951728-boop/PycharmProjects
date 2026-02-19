# Функции програмированния
# 1 нефункцианальная функция-работает с внешними параметрами,
# и использует их для изменения результата
# x=0
# def increase(x):
#     x+=1
# print(x)
# increase(1)
# print(x)
#--------------------------------------------
x=0
def increase():
    global x
    x+=1
print(x)
increase()
print(x)
increase()
print(x)
increase()
increase()
print(x)
# 2 Функциональная функция-не работает
# с внешними областями(функция является самостоятельной подпрограммой)
def increase_func(var):
    return var+1
print(x)
x=increase_func(0)
print(x)