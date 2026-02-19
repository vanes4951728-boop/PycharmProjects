my_set_1={'a','b','c'}

for i in my_set_1:
    print(i)
# ----------
# преобразовать список во множество
my_set=set(['a','b','c'])
print(my_set)

# вывод циклом набора элементов множества
for i in my_set:
    print(i)

if 'a' in my_set:
    print("'a' находиться во множестве",my_set)
if 100 not in my_set:
    print("100 не находиться во множестве", my_set)
# ---------------------
# sorted()
# сортировка элементов множества возвращает список
my_set_2={1,1000000,3,900,-2,0}
print(my_set_2)
my_list=sorted(my_set_2)
print(my_list)
print(type(my_list))
try:
    print(sorted({'a',1}))
except TypeError:
    print('TypeError: разные типы данных во множестве')

my_set_x={'a','b','c'}
for i in sorted(my_set_x):
    print(i)