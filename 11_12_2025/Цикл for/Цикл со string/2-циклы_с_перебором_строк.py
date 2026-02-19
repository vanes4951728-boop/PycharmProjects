from itertools import count

s="hello!"
# переменной будет передавать значения каждого элемента строки s
# i="h"
# i='e'
# i='l'
# i='l'
# i="o"
# i='!'
for i in s:
    # print(i)
    pass #особый оператор заглушка, который не выполняет никаких действий
# выведет последнюю итерацию в цикле(из строки выведет символ:!)
print(i)

str1='бананы,йогурт,творог,сметана,помидоры'
# создание списка(элементы определяются разделением  запятой)
l1=str1.split(',')
print(l1)
for word in l1:
    print(word)

# если несколько  разделителей
import re
text="яблоко, молоко; масло: виноград"
result=re.split(r'[:,;\s]+',text)
print(result)

# ограничение кол-ва разбиений
r1=str1.split(',',3)
print(r1)


for w in result:
    #print(w)
    pass
print(w)
#1
print(result[2])
#2
index=0
for w in result:
    if index==2:
        print(w)
        index+=1
#--------------------------------------------

s1='hello'
index=0
for i in s1:
    index+=1
    print(f'Элемент {i}->индекс:{index}')
length=index
print(f'Кол-во элементов в строке   {s1} = {length}')
print(f'Кол-во элементов в строке   {s1} = {len(s1)}')

print('----------------------------')

# 3
# continue пропускает итерацию
s2='hello'
for i in s2:
    if i=='e':
        continue
    print(i,end=' ')

print()
# 4
# break выходит из цикла
s3='hello!'
for i in s3:
    if i=="l":
        break
    print(i,end=' ')
