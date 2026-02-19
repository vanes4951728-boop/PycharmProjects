# кортеж
my_tuple=(1,2,3,4,5)
print(type(my_tuple))
print(my_tuple)


# список
my_list=[1,2,3,4,5]
print(my_list[0])
my_list[0]=7
print(my_list)
#---------------------------------
print(my_tuple[0])
try:
    my_tuple[0]=7
except TypeError:
    print('Кортежи не изменяемые')
fruits=('apple','melon','watermelon')
for fruit in fruits:
    print(fruit)
    