# пустой список
dict1={}

# print(type(dict1))

auto={"Company":"BMW","Model":525,"year":2018,'engine':2.5}

print(auto)
# ключи словаря
print(auto.keys())
# значения словаря
print(auto.values())
# пара ключ:значения
print(auto.items())

print(auto['Company'])
print(auto['Model'])
print('----'*10)

# перебор циклом пар ключ:значение
for key,value in auto.items():
    print(key,':',value)
print()
# перебор циклом ключей
for key in auto.keys():
    print(key)
print()
# перебор циклом значений
for value in auto.values():
    print(value)
