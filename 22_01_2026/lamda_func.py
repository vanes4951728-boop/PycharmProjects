# l=1[number for number in [1,2,3,4,5,6,7]number%2==0]
# print(l1)

# lamda -ключевое слово лямда (анонимная функция)-используется для написания коротких и простых функций которые
# выполняют небольшие задачи

# lamda аргумент(ы): выражение

is_even=lambda num: num%2==0
print(is_even(8))
is_odd=lambda num: num%2!=0
print(is_odd(9))
# ------------------------------------
# map()
l2=[number for number in range(30) if number%2==0]
l2_new=list(map(lambda x:x*2,l2))
print(l2)
print(l2_new)
#------------------------------------------
# reduce()
from functools import reduce
summa=reduce(lambda x,y:x+y,l2)
print(summa)

max_number=lambda a,b:a if a>b else b
print(max_number(16,91))
# ----------------------------------------
# Найти второй наибольший элемент во вложенных списках и вывести список из этих элементов
l_current=[[10,13,9],[1,16,18,91],[9,13,33,56]]
list_sorted=lambda l:(sorted(i) for i in l)
# -------------------------
# print(list(list_sorted(l_current)))
# l2=[y[len(y)-2] for y in l_current]
# print(l2)
# --------------------------------------
second_largest=lambda x, func:[y[len(y)-2]for y in func (x)]
largest=lambda x, func:[y[len(y)-2]for y in func(x)]
r=second_largest(l_current,list_sorted)
print(r)
# --------------------------------------------------------
# filter()
mylist=[i for i in range(20)]
mylist_even=list(filter(lambda i:(i%2==0),mylist))
print(mylist_even)