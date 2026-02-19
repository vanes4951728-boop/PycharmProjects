from pickletools import string1


def SummList(lst):
    summ=0
    for i in lst:
        summ+=int(i)
    return summ

lst1=[1,7,8,9,0,10]
print(SummList(lst1))
# myList=input('Введите числа: ').split(",")
# print(SummList(myList))
def SummListEven(lst):
    summ=0
    for i in lst:
        if i%2==0:
            summ+=i
    return summ
print(SummListEven(lst1))
s1=SummListEven(lst1)
print('Сумма четных элементов списка', lst1, "равна",s1)
#-------------------------------------------------------
# Написать функцию fib,которая возвращает n-e число Фибоначчи
# 1 1 2 3 5 8 13 21 34
def fib(n):
    # локальная область видимости
    a,b=0,1
    if n==a:
        return 0
    for i in range(1,n):
        a,b=b,a+b
    return b
print(fib(1))
print(fib(0))
print()
for i in range(10):
    print(fib(i))

list_fib=[str(fib(x)) for x in range(10)]
fib_string=','.join(list_fib)
print(fib_string)