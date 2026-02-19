fruits=('apple','melon','watermelon')
print(f'длина кортежа {fruits}={len(fruits)}')

for i in range(len(fruits)):
     print(i)
print(fruits[i],':',i)

print('Индекс элемента "apple" ->' ,fruits.index('apple'))

t1=(1,1,3,4,5,1)
print('Кол-во повторений числа 1 в кортеже' ,t1,"равно",t1.count(1))
#--------------------------------------------------------
print(max(fruits))
print(min(fruits))

print(len(fruits))
# --------------
print('---'*8)
print(max(t1))
print(min(t1))
print(len(t1))
# --------------
fruits_1=('apple','melon','watermelon')
t_1=(1,2,3,4,5)

print(1 in t_1)
print('apple' in fruits_1)
# False
print('grape' in fruits_1)
# False
print(10 in t_1)

# ------------------
print(fruits_1+t_1)
print(fruits_1*3)
# -------------------
l1=[1,2,3,4,5]
print(l1)
l1.append(6)
print(l1)
# --------
# Методы не будут работать для кортежей
# l1.append()
# l1.remove()
# l1.insert()
# l1.reverse()
# l1.sort()
# -----------------------------
# Пустой список
a=[1]
a_t=()
print(type(a_t))

a_t1=(1)
print(type(a_t1))
#-------------------
a_tuple1=(1,)
print(a_tuple1)
print(type(a_tuple1))
