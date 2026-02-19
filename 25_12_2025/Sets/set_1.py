animals_and_num={'cat',1,'dog',2,'parrot',3,'fish',4,'turtle'}

print(animals_and_num)

list1=[1,1,1,3,5,1]

# set()-преобразует списки во множество
set1=set(list1)
print(set1)
print(type(set1))
# --------
# преобразование множество в список
l1=list(set1)
print(l1)
print(type(l1))
# ---------------------
# пустое множество
empty_set=set()
print(empty_set)
print(type(empty_set))
# ------------------
# len()- можно узнать длину множества
print(len(animals_and_num))
print(len({1,1,1,3,5,1}))
print(len({"Company":"BMW","Model":525,"year":2018,'engine':2.5}))
# -------------------
# set.add()-добавление элемента во множество
my_set=set()
my_set.add('a')
my_set.add('b')
my_set.add('c')
my_set.add('a')
# выведет множество только с оригинальными значениями элементов, дубликаты удаляются
print(my_set)
# -------------------
# set.discard()-удаляет элемент из множества
my_set.discard('a')
print(my_set)
my_set.discard('l') # если элемент не найден, не сообщит об ошибке
# ----------
# set.remove()-тоже самое, что и discard, но сообщает об ошибке, если элемент не найден
my_set_1={'apple',"banana","grape","melon"}
try:
    my_set_1.remove('kiwi')
except KeyError:
    print('элемент не найден')
# ----------
# set.pop()-удаляет и получает произвольный элемент множества,
# а если множество пустое, то возвращает ошибку
elem=my_set_1.pop()
print(elem)
print(my_set_1)
# ***
es=set()
try:
    e=es.pop()
except KeyError:
    print('пустое множество!')
# ------
# set.clear()-удаляет все элементы множества
my_set_2={'apple',"banana","grape","melon"}
my_set_2.clear()
print(my_set_2)
# ----
# set.copy()-возвращает неглубокую копию набора
my_set_3={'apple',"banana","grape","melon"}
my_set_4=my_set_3.copy()
my_set_5=my_set_3
my_set_3.clear()

print(my_set_3)
print(my_set_4)
print(my_set_5)