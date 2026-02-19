#1
# создать  пустой список
from os.path import split

a=[]
print(type(a))

# список может состоять из строковых данных
b=['Ivan',"Mary","Boris"]
# список может состоять из числовых данных
c=[1,2,3,4,5]
# список может состоят из различных типов данных
d=['ivan',1,True,[1,2,3]]
# 2
# создать пустой список
empty_list=list()
print(type(empty_list))

e=[['Anna',4.4,True],['Mary',5,False]]
print(type(e))
# ----------------------
# number_int=5
# number_float=6.1
# print(float(number_int))
# print(int(number_float))
# # -----------------
# str1='5'
# n_str=float(str1)
# print(n_str)
# -------------------
word='Hello World!'
my_list=list(word)
print(my_list)

word1=' Hello World! '
my_list_1=list(word1.strip())
print(my_list_1)

word2=word
my_list_2=list(word2.strip('!'))
print(my_list_2)
# ------------------
w3=' Hello world! '
l3=w3.split()
l4=w3.strip().strip('!').split()
print(type(l4))
print(l3)
print(l4)
# ---------------
# строка
colors_str='красный,зеленый,синий'
# split-сканирует строку с разделителем(по умолчанию-пробел),
# а затем преобразует строку в список
colors=colors_str.split(',')
print(colors)
# длина списка
print(len(colors))

print(colors[0])
print(colors[1])
print(colors[2])

# последний элемент списка
print(colors[-1])
print(colors[len(colors)-1])

# ---------------------------------
word3='Hello world !'

my_list_3=list(word3)

print(my_list_3)

# срез(слайс)
print(my_list_3[1:9])

# через один элемент-шаг 2
print(my_list_3[::2])



