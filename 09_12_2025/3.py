# number=163 int
# word='bububu'
# list1=['apple',"orange","lemon","waterlemon",'melon']
# length_w=len(word)
# print(length_w)
#
#
# print(len(list1))
#
# password=input('Введите пароль: ')
# if 3<=len(password)<=8:
#     print(f'Пароль {password} принят')
# else:
#     print("Пароль введен неверно")

#-------------------------------------------

# Множество ветвлений
# Операторы ветвлений могут быть встроены в действие

login=input('Введите ник: ')

if 4<len(login)<=10:
    pass #Заглушка
    age = int(input("Введите возраст: "))
    if age >= 18:
        # pass
        password = input('Введите пароль: ')
        if password == 'abra' or password == 'cadabra' or password == '1234567890':
            print(True)
        else:
            print("Пароль введен не верно")
    else:
        print("Warning! нет доступа!")
else:
    print('Нbgик не соответствует условию')