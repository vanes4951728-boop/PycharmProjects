auto={"Company":"BMW","Model":525,"year":2018,'engine':2.5}

print(auto['Model'])
try:
    print(auto['Color'])
except KeyError:
    print('нет такого ключа')

# метод get()-возвращает значение элемента,
# но если элемент не будет найден, то получим оповещение
print(auto.get('Model'))
print(auto.get('Color','Ключ Color не найден'))
print()
# перебор циклом ключей
for i in auto:
    print(i)
# --------------
# pop()-получение элемента, с вырезанием его из словаря
engine=auto.pop('engine')
print(engine)
print(auto)
# ------------------
# update()-добавление элементов в словарь
# auto.update(engine) #Error - не задан ключ

# 1
auto.update(engine=2.5)
print(auto)
# 2
auto.update({'type':"Cabrio",'color':'White'})
print(auto)